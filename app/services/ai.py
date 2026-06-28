import base64
import json
import mimetypes
import os

import requests


OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


ANALYSIS_PROMPT = """\
Você é um especialista em criação de thumbnails para YouTube com profundo conhecimento em psicologia visual, design gráfico e estratégias de engajamento de conteúdo digital.

Você receberá <<N>> frames extraídos do vídeo "<<TITLE>>" em ordem cronológica. Sua tarefa é analisar cada frame e selecionar o MELHOR para ser usado como thumbnail do vídeo no YouTube.

## CRITÉRIOS DE AVALIAÇÃO (em ordem de prioridade)

### 1. Impacto Visual Imediato (peso 35%)
- O frame chama atenção em menos de 2 segundos?
- Há contraste visual forte entre elementos principais e fundo?
- A composição é clara mesmo em tamanho reduzido (miniatura 168×94px)?
- Existe um ponto focal claro que direciona o olhar?

### 2. Expressão e Emoção Humana (peso 25%)
- Se houver pessoas: a expressão facial é intensa, autêntica ou intrigante?
- Evite frames com olhos fechados, expressões neutras ou bocas em posição desfavorável
- Expressões de surpresa, alegria intensa, determinação ou choque performam melhor
- Se não houver pessoas: há algum elemento que transmite emoção ou curiosidade?

### 3. Contexto e Relevância do Conteúdo (peso 20%)
- O frame representa bem o tema central do vídeo?
- Um espectador que vê apenas este frame entende do que o vídeo se trata?
- O frame cria curiosidade ou antecipação sem entregar o spoiler principal?
- Evite frames de introdução/abertura genéricos

### 4. Qualidade Técnica da Imagem (peso 15%)
- O frame está nítido e sem motion blur significativo?
- A iluminação é adequada — sem subexposição ou superexposição extrema?
- O enquadramento é equilibrado?

### 5. Potencial para Composição com Texto (peso 5%)
- Há espaço visual para adicionar título sem cobrir elementos importantes?
- O frame tem áreas de cor uniforme ou desfocadas onde texto seria legível?

## FORMATO DE RESPOSTA

Responda EXCLUSIVAMENTE em JSON válido, sem markdown, sem texto fora do JSON:

{
  "best_frame_index": <número inteiro, 0-based, indicando qual frame é o melhor>,
  "justification": "<justificativa em português, 2-4 frases explicando por que este frame foi escolhido com base nos critérios acima>",
  "suggested_title": "<título sugerido para a thumbnail, máximo 6 palavras, em maiúsculas, impactante e que gere curiosidade>",
  "suggested_eyebrow": "<texto curto para aparecer acima do título, máximo 2 palavras, ex: TUTORIAL, PARTE 1, EXCLUSIVO, REVELADO>",
  "frames_ranking": [
    {
      "index": <0-based>,
      "score": <0-100>,
      "reason": "<uma frase curta>"
    }
  ]
}

## ANÁLISE DOS FRAMES

Analise cada frame numerado abaixo (Frame 0, Frame 1, ...) e aplique os critérios acima.
"""


def _frame_to_data_url(path: str) -> str:
    mime, _ = mimetypes.guess_type(path)
    mime = mime or "image/jpeg"
    with open(path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def _build_messages(frames: list[str], video_title: str):
    prompt = ANALYSIS_PROMPT.replace("<<N>>", str(len(frames))).replace(
        "<<TITLE>>", video_title
    )

    content = [{"type": "text", "text": prompt}]
    for idx, frame_path in enumerate(frames):
        content.append(
            {"type": "text", "text": f"Frame {idx}:"}
        )
        content.append(
            {
                "type": "image_url",
                "image_url": {"url": _frame_to_data_url(frame_path)},
            }
        )

    return [{"role": "user", "content": content}]


def analyze_frames(
    frames: list[str], video_title: str, api_key: str, model: str
) -> dict:
    if not api_key:
        raise ValueError("OPENROUTER_API_KEY não configurada.")

    if not frames:
        raise ValueError("Nenhum frame foi extraído para análise.")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://thumbnail-gen.local",
        "X-Title": "YouTube Thumbnail Generator",
    }

    payload = {
        "model": model,
        "messages": _build_messages(frames, video_title),
        "temperature": 0.2,
    }

    response = requests.post(
        OPENROUTER_URL, headers=headers, json=payload, timeout=120
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"OpenRouter respondeu com status {response.status_code}: {response.text}"
        )

    try:
        data = response.json()
        content = data["choices"][0]["message"]["content"]
    except (KeyError, json.JSONDecodeError) as exc:
        raise RuntimeError("Resposta inesperada da API OpenRouter.") from exc

    parsed = _parse_content(content)

    best_index = int(parsed.get("best_frame_index", 0))
    if best_index < 0 or best_index >= len(frames):
        best_index = 0

    ranking = parsed.get("frames_ranking") or []
    suggested_frames = _build_suggested_frames(frames, best_index, ranking)

    return {
        "best_frame_index": best_index,
        "best_frame_path": os.path.abspath(frames[best_index]),
        "best_frame_filename": os.path.basename(frames[best_index]),
        "justification": parsed.get("justification", ""),
        "suggested_title": parsed.get("suggested_title", ""),
        "suggested_eyebrow": parsed.get("suggested_eyebrow", ""),
        "frames_ranking": ranking,
        "suggested_frames": suggested_frames,
    }


def _build_suggested_frames(
    frames: list[str], best_index: int, ranking: list
) -> list[dict]:
    ranked = []
    if ranking:
        seen = set()
        normalized = []
        for item in ranking:
            try:
                idx = int(item.get("index"))
            except (TypeError, ValueError):
                continue
            if idx < 0 or idx >= len(frames) or idx in seen:
                continue
            seen.add(idx)
            try:
                score = float(item.get("score", 0))
            except (TypeError, ValueError):
                score = 0.0
            normalized.append(
                {
                    "index": idx,
                    "filename": os.path.basename(frames[idx]),
                    "score": score,
                    "reason": str(item.get("reason", "")),
                }
            )
        normalized.sort(key=lambda x: x["score"], reverse=True)
        ranked = normalized[:5]

    if not ranked:
        ranked = [
            {
                "index": i,
                "filename": os.path.basename(frames[i]),
                "score": 0.0,
                "reason": "",
            }
            for i in range(min(5, len(frames)))
        ]

    if all(r["index"] != best_index for r in ranked) and best_index < len(frames):
        ranked.insert(
            0,
            {
                "index": best_index,
                "filename": os.path.basename(frames[best_index]),
                "score": 100.0,
                "reason": "Melhor frame selecionado pela IA",
            },
        )
        ranked = ranked[:5]

    return ranked


def _parse_content(content: str) -> dict:
    text = content.strip()
    if text.startswith("```"):
        text = text.strip("`")
        if text.lower().startswith("json"):
            text = text[4:]
        text = text.strip()
        if text.lower().endswith("json"):
            text = text[:-4].strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end != -1 and end > start:
            return json.loads(text[start : end + 1])
        raise ValueError("Resposta da IA não é um JSON válido.")