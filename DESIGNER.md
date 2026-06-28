# designer.md — Bootstrap 5 + Bootstrap Icons

Referência rápida para projetos usando Bootstrap 5 e Bootstrap Icons.  
Stack padrão: Python/Flask + HTMX + Bootstrap 5 + Bootstrap Icons.

---

## CHAMADA LOCAL DO BOOTSTRAP

```html
<!-- Bootstrap 5 CSS -->
<link href="{{ url_for('static', filename='node_modules/bootstrap/dist/css/bootstrap.min.css') }}" rel="stylesheet" crossorigin="anonymous">

<!-- Bootstrap Icons CSS -->
<link href="{{ url_for('static', filename='node_modules/bootstrap-icons/font/bootstrap-icons.min.css') }}" rel="stylesheet" crossorigin="anonymous">

<!-- Bootstrap 5 JS Bundle (inclui Popper) -->
<script src="{{ url_for('static', filename='node_modules/bootstrap/dist/js/bootstrap.bundle.min.js') }}"></script>

<!-- CSS para Customizações -->
<link href="{{ url_for('static', filename='css/custom.css') }}" rel="stylesheet">

```

---

## Grid System

O grid é baseado em **12 colunas** com 6 breakpoints.

| Breakpoint | Prefixo   | Largura mínima |
|------------|-----------|----------------|
| Extra small | (nenhum) | < 576px        |
| Small       | `sm`     | ≥ 576px        |
| Medium      | `md`     | ≥ 768px        |
| Large       | `lg`     | ≥ 992px        |
| Extra large | `xl`     | ≥ 1200px       |
| XXL         | `xxl`    | ≥ 1400px       |

### Estrutura básica

```html
<div class="container">
  <div class="row">
    <div class="col-md-8">Principal</div>
    <div class="col-md-4">Sidebar</div>
  </div>
</div>
```

### Variações de container

```html
<div class="container">        <!-- Largura máxima por breakpoint -->
<div class="container-fluid"> <!-- 100% sempre -->
<div class="container-md">    <!-- Fluido até md, fixo acima -->
```

### Alinhamento no grid

```html
<!-- Alinhamento vertical (row) -->
<div class="row align-items-start">
<div class="row align-items-center">
<div class="row align-items-end">

<!-- Alinhamento horizontal (row) -->
<div class="row justify-content-start">
<div class="row justify-content-center">
<div class="row justify-content-end">
<div class="row justify-content-between">
<div class="row justify-content-around">
<div class="row justify-content-evenly">

<!-- Offset de colunas -->
<div class="col-md-4 offset-md-4">  <!-- centraliza -->
```

---

## Espaçamento

Escala de `0` a `5` (e `auto`). Unidade base: `0.25rem` (4px).

| Valor | Tamanho |
|-------|---------|
| 0     | 0       |
| 1     | 4px     |
| 2     | 8px     |
| 3     | 16px    |
| 4     | 24px    |
| 5     | 48px    |

```html
<!-- Margin -->
m-{valor}     mt- mr- mb- ml- mx- my-

<!-- Padding -->
p-{valor}     pt- pr- pb- pl- px- py-

<!-- Responsivo -->
mt-md-3   px-lg-5

<!-- Exemplos -->
<div class="mb-3 px-4 mt-md-5">
```

---

## Tipografia

### Tamanhos de heading

```html
<h1 class="display-1">Display 1</h1>   <!-- Maior exibição -->
<h1 class="display-6">Display 6</h1>   <!-- Menor display -->

<h1> ... <h6>   <!-- Headings padrão -->

<!-- Utilitários de tamanho de fonte -->
<p class="fs-1">fs-1 (maior)</p>
<p class="fs-6">fs-6 (menor)</p>
```

### Peso e estilo

```html
<p class="fw-bold">Bold</p>
<p class="fw-semibold">Semibold</p>
<p class="fw-normal">Normal</p>
<p class="fw-light">Light</p>
<p class="fst-italic">Itálico</p>
```

### Alinhamento e transformação

```html
<p class="text-start">Esquerda</p>
<p class="text-center">Centro</p>
<p class="text-end">Direita</p>

<p class="text-uppercase">UPPERCASE</p>
<p class="text-lowercase">lowercase</p>
<p class="text-capitalize">Capitalize</p>

<p class="text-truncate">Texto truncado com reticências...</p>
<p class="text-break">Quebra palavra longa</p>
```

### Cores de texto

```html
<p class="text-primary">Primary</p>
<p class="text-secondary">Secondary</p>
<p class="text-success">Success</p>
<p class="text-danger">Danger</p>
<p class="text-warning">Warning</p>
<p class="text-info">Info</p>
<p class="text-light">Light</p>
<p class="text-dark">Dark</p>
<p class="text-muted">Muted</p>
<p class="text-white">White</p>

<!-- Com opacidade -->
<p class="text-primary text-opacity-75">75% opacidade</p>
<p class="text-primary text-opacity-50">50% opacidade</p>
```

---

## Cores de fundo

```html
<div class="bg-primary">Primary</div>
<div class="bg-secondary">Secondary</div>
<div class="bg-success">Success</div>
<div class="bg-danger">Danger</div>
<div class="bg-warning">Warning</div>
<div class="bg-info">Info</div>
<div class="bg-light">Light</div>
<div class="bg-dark">Dark</div>
<div class="bg-body">Body</div>
<div class="bg-transparent">Transparente</div>

<!-- Gradiente -->
<div class="bg-primary bg-gradient">Com gradiente</div>

<!-- Opacidade -->
<div class="bg-success bg-opacity-25">25% opacidade</div>
<div class="bg-success bg-opacity-50">50%</div>
<div class="bg-success bg-opacity-75">75%</div>
```

---

## Flexbox Utilities

```html
<!-- Ativar flex -->
<div class="d-flex">...</div>
<div class="d-inline-flex">...</div>

<!-- Direção -->
<div class="flex-row">        <!-- padrão -->
<div class="flex-column">
<div class="flex-row-reverse">
<div class="flex-column-reverse">

<!-- Wrap -->
<div class="flex-wrap">
<div class="flex-nowrap">
<div class="flex-wrap-reverse">

<!-- Justify content -->
<div class="d-flex justify-content-start">
<div class="d-flex justify-content-center">
<div class="d-flex justify-content-end">
<div class="d-flex justify-content-between">
<div class="d-flex justify-content-around">
<div class="d-flex justify-content-evenly">

<!-- Align items -->
<div class="d-flex align-items-start">
<div class="d-flex align-items-center">
<div class="d-flex align-items-end">
<div class="d-flex align-items-stretch">
<div class="d-flex align-items-baseline">

<!-- Crescimento e encolhimento de filho -->
<div class="flex-grow-1">Cresce</div>
<div class="flex-shrink-0">Não encolhe</div>

<!-- Gap entre filhos -->
<div class="d-flex gap-2">...</div>
<div class="d-flex gap-3">...</div>
```

---

## Display Utilities

```html
<div class="d-none">         <!-- Escondido sempre -->
<div class="d-block">        <!-- Block -->
<div class="d-inline">       <!-- Inline -->
<div class="d-inline-block"> <!-- Inline-block -->
<div class="d-flex">         <!-- Flex -->
<div class="d-grid">         <!-- Grid -->

<!-- Responsivo -->
<div class="d-none d-md-block">   <!-- Oculto em mobile, visível em md+ -->
<div class="d-block d-md-none">   <!-- Visível em mobile, oculto em md+ -->
```

---

## Botões

```html
<!-- Variantes sólidas -->
<button class="btn btn-primary">Primary</button>
<button class="btn btn-secondary">Secondary</button>
<button class="btn btn-success">Success</button>
<button class="btn btn-danger">Danger</button>
<button class="btn btn-warning">Warning</button>
<button class="btn btn-info">Info</button>
<button class="btn btn-light">Light</button>
<button class="btn btn-dark">Dark</button>

<!-- Outline -->
<button class="btn btn-outline-primary">Outline Primary</button>
<button class="btn btn-outline-danger">Outline Danger</button>

<!-- Tamanhos -->
<button class="btn btn-primary btn-sm">Pequeno</button>
<button class="btn btn-primary btn-lg">Grande</button>

<!-- Largura total -->
<button class="btn btn-primary w-100">Full width</button>

<!-- Estado -->
<button class="btn btn-primary" disabled>Desativado</button>
<button class="btn btn-primary active">Ativo</button>

<!-- Link como botão -->
<a href="#" class="btn btn-primary" role="button">Link</a>

<!-- Com ícone -->
<button class="btn btn-primary">
  <i class="bi bi-save me-1"></i> Salvar
</button>

<!-- Apenas ícone -->
<button class="btn btn-outline-secondary">
  <i class="bi bi-trash"></i>
</button>
```

---

## Formulários

```html
<!-- Input padrão -->
<div class="mb-3">
  <label for="nome" class="form-label">Nome</label>
  <input type="text" class="form-control" id="nome" placeholder="Seu nome">
</div>

<!-- Select -->
<div class="mb-3">
  <label class="form-label">Opção</label>
  <select class="form-select">
    <option>Escolha...</option>
    <option>Opção 1</option>
  </select>
</div>

<!-- Textarea -->
<textarea class="form-control" rows="3"></textarea>

<!-- Checkbox -->
<div class="form-check">
  <input class="form-check-input" type="checkbox" id="check1">
  <label class="form-check-label" for="check1">Concordo</label>
</div>

<!-- Radio -->
<div class="form-check">
  <input class="form-check-input" type="radio" name="opcoes" id="r1">
  <label class="form-check-label" for="r1">Opção 1</label>
</div>

<!-- Switch -->
<div class="form-check form-switch">
  <input class="form-check-input" type="checkbox" role="switch" id="switch1">
  <label class="form-check-label" for="switch1">Ativar</label>
</div>

<!-- Input com ícone (input-group) -->
<div class="input-group mb-3">
  <span class="input-group-text"><i class="bi bi-search"></i></span>
  <input type="text" class="form-control" placeholder="Buscar...">
  <button class="btn btn-primary">Buscar</button>
</div>

<!-- Validação -->
<input type="text" class="form-control is-valid">
<div class="valid-feedback">Correto!</div>

<input type="text" class="form-control is-invalid">
<div class="invalid-feedback">Campo obrigatório.</div>

<!-- Tamanhos -->
<input class="form-control form-control-sm">
<input class="form-control form-control-lg">

<!-- Floating labels -->
<div class="form-floating mb-3">
  <input type="email" class="form-control" id="email" placeholder="email">
  <label for="email">Email</label>
</div>
```

---

## Cards

```html
<!-- Card básico -->
<div class="card">
  <div class="card-body">
    <h5 class="card-title">Título</h5>
    <p class="card-text">Conteúdo do card.</p>
    <a href="#" class="btn btn-primary">Ação</a>
  </div>
</div>

<!-- Card com imagem no topo -->
<div class="card">
  <img src="..." class="card-img-top" alt="...">
  <div class="card-body">
    <h5 class="card-title">Título</h5>
    <p class="card-text">Texto aqui.</p>
  </div>
</div>

<!-- Card com header e footer -->
<div class="card">
  <div class="card-header">Header</div>
  <div class="card-body">
    <p class="card-text">Conteúdo.</p>
  </div>
  <div class="card-footer text-muted">Footer</div>
</div>

<!-- Card colorido -->
<div class="card text-white bg-primary">
  <div class="card-body">
    <h5 class="card-title">Primary card</h5>
  </div>
</div>

<!-- Card deck (grid de cards) -->
<div class="row row-cols-1 row-cols-md-3 g-4">
  <div class="col">
    <div class="card h-100">...</div>
  </div>
</div>
```

---

## Navbar

```html
<nav class="navbar navbar-expand-lg navbar-dark bg-dark">
  <div class="container">
    <a class="navbar-brand" href="#">Marca</a>
    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navMenu">
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse" id="navMenu">
      <ul class="navbar-nav me-auto mb-2 mb-lg-0">
        <li class="nav-item">
          <a class="nav-link active" href="#">Home</a>
        </li>
        <li class="nav-item">
          <a class="nav-link" href="#">Sobre</a>
        </li>
        <li class="nav-item dropdown">
          <a class="nav-link dropdown-toggle" href="#" data-bs-toggle="dropdown">Mais</a>
          <ul class="dropdown-menu">
            <li><a class="dropdown-item" href="#">Item 1</a></li>
            <li><a class="dropdown-item" href="#">Item 2</a></li>
            <li><hr class="dropdown-divider"></li>
            <li><a class="dropdown-item" href="#">Separado</a></li>
          </ul>
        </li>
      </ul>
      <form class="d-flex">
        <input class="form-control me-2" type="search" placeholder="Buscar">
        <button class="btn btn-outline-light" type="submit">Buscar</button>
      </form>
    </div>
  </div>
</nav>
```

---

## Modal

```html
<!-- Botão de trigger -->
<button class="btn btn-primary" data-bs-toggle="modal" data-bs-target="#meuModal">
  Abrir Modal
</button>

<!-- Modal -->
<div class="modal fade" id="meuModal" tabindex="-1">
  <div class="modal-dialog">
    <div class="modal-content">
      <div class="modal-header">
        <h5 class="modal-title">Título</h5>
        <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
      </div>
      <div class="modal-body">
        Conteúdo do modal aqui.
      </div>
      <div class="modal-footer">
        <button class="btn btn-secondary" data-bs-dismiss="modal">Fechar</button>
        <button class="btn btn-primary">Salvar</button>
      </div>
    </div>
  </div>
</div>

<!-- Tamanhos do modal -->
<div class="modal-dialog modal-sm">     <!-- Pequeno -->
<div class="modal-dialog modal-lg">     <!-- Grande -->
<div class="modal-dialog modal-xl">     <!-- Extra grande -->
<div class="modal-dialog modal-fullscreen"> <!-- Tela cheia -->
```

---

## Alerts

```html
<div class="alert alert-primary" role="alert">Primary alert</div>
<div class="alert alert-success" role="alert">Sucesso!</div>
<div class="alert alert-danger" role="alert">Erro!</div>
<div class="alert alert-warning" role="alert">Atenção!</div>
<div class="alert alert-info" role="alert">Informação.</div>

<!-- Com botão de fechar -->
<div class="alert alert-warning alert-dismissible fade show" role="alert">
  Atenção!
  <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
</div>

<!-- Com link -->
<div class="alert alert-info">
  Veja mais em <a href="#" class="alert-link">este link</a>.
</div>
```

---

## Badges

```html
<span class="badge bg-primary">Novo</span>
<span class="badge bg-danger">3</span>
<span class="badge bg-success">Ativo</span>

<!-- Pill (arredondado) -->
<span class="badge rounded-pill bg-primary">99+</span>

<!-- Em botão -->
<button class="btn btn-primary">
  Mensagens <span class="badge bg-danger ms-1">4</span>
</button>
```

---

## Tabelas

```html
<table class="table">
  <thead>
    <tr>
      <th>#</th>
      <th>Nome</th>
      <th>Status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <td>João</td>
      <td><span class="badge bg-success">Ativo</span></td>
    </tr>
  </tbody>
</table>

<!-- Variações -->
<table class="table table-striped">        <!-- Listrado -->
<table class="table table-hover">          <!-- Hover highlight -->
<table class="table table-bordered">       <!-- Com bordas -->
<table class="table table-borderless">     <!-- Sem bordas -->
<table class="table table-sm">             <!-- Compacta -->
<table class="table table-dark">           <!-- Tema escuro -->
<table class="table caption-top">          <!-- Caption acima -->

<!-- Responsiva -->
<div class="table-responsive">
  <table class="table">...</table>
</div>
```

---

## Progress Bar

```html
<!-- Básica -->
<div class="progress">
  <div class="progress-bar" style="width: 60%"></div>
</div>

<!-- Com label e variante -->
<div class="progress" style="height: 25px;">
  <div class="progress-bar bg-success" style="width: 75%">75%</div>
</div>

<!-- Animada -->
<div class="progress">
  <div class="progress-bar progress-bar-striped progress-bar-animated bg-info" style="width: 50%"></div>
</div>

<!-- Múltiplas barras -->
<div class="progress">
  <div class="progress-bar bg-success" style="width: 40%"></div>
  <div class="progress-bar bg-warning" style="width: 25%"></div>
  <div class="progress-bar bg-danger" style="width: 15%"></div>
</div>
```

---

## Spinners

```html
<!-- Borda giratória -->
<div class="spinner-border text-primary" role="status">
  <span class="visually-hidden">Carregando...</span>
</div>

<!-- Crescente -->
<div class="spinner-grow text-success" role="status">
  <span class="visually-hidden">Carregando...</span>
</div>

<!-- Tamanhos -->
<div class="spinner-border spinner-border-sm"></div>

<!-- No botão -->
<button class="btn btn-primary" disabled>
  <span class="spinner-border spinner-border-sm me-2"></span>
  Carregando...
</button>
```

---

## Toast

```html
<!-- Container de posicionamento -->
<div class="toast-container position-fixed bottom-0 end-0 p-3">
  <div id="meuToast" class="toast" role="alert">
    <div class="toast-header">
      <strong class="me-auto">Notificação</strong>
      <small>agora</small>
      <button type="button" class="btn-close" data-bs-dismiss="toast"></button>
    </div>
    <div class="toast-body">
      Operação realizada com sucesso!
    </div>
  </div>
</div>

<!-- Ativar via JS -->
<script>
  const toast = new bootstrap.Toast(document.getElementById('meuToast'));
  toast.show();
</script>
```

---

## Tooltip e Popover

```html
<!-- Tooltip (requer inicialização JS) -->
<button class="btn btn-secondary" data-bs-toggle="tooltip" title="Dica aqui!">
  Hover em mim
</button>

<!-- Popover -->
<button class="btn btn-secondary"
  data-bs-toggle="popover"
  data-bs-title="Título"
  data-bs-content="Conteúdo do popover.">
  Clique
</button>

<!-- Inicializar todos os tooltips -->
<script>
  const tooltips = document.querySelectorAll('[data-bs-toggle="tooltip"]');
  tooltips.forEach(el => new bootstrap.Tooltip(el));

  const popovers = document.querySelectorAll('[data-bs-toggle="popover"]');
  popovers.forEach(el => new bootstrap.Popover(el));
</script>
```

---

## Accordion

```html
<div class="accordion" id="accordionEx">
  <div class="accordion-item">
    <h2 class="accordion-header">
      <button class="accordion-button" type="button" data-bs-toggle="collapse" data-bs-target="#item1">
        Item 1
      </button>
    </h2>
    <div id="item1" class="accordion-collapse collapse show" data-bs-parent="#accordionEx">
      <div class="accordion-body">Conteúdo do item 1.</div>
    </div>
  </div>
  <div class="accordion-item">
    <h2 class="accordion-header">
      <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#item2">
        Item 2
      </button>
    </h2>
    <div id="item2" class="accordion-collapse collapse" data-bs-parent="#accordionEx">
      <div class="accordion-body">Conteúdo do item 2.</div>
    </div>
  </div>
</div>
```

---

## Tabs

```html
<ul class="nav nav-tabs" id="minhaTab">
  <li class="nav-item">
    <button class="nav-link active" data-bs-toggle="tab" data-bs-target="#tab1">Tab 1</button>
  </li>
  <li class="nav-item">
    <button class="nav-link" data-bs-toggle="tab" data-bs-target="#tab2">Tab 2</button>
  </li>
</ul>
<div class="tab-content pt-3">
  <div class="tab-pane fade show active" id="tab1">Conteúdo da Tab 1.</div>
  <div class="tab-pane fade" id="tab2">Conteúdo da Tab 2.</div>
</div>

<!-- Pills -->
<ul class="nav nav-pills">
  <li class="nav-item">
    <button class="nav-link active" data-bs-toggle="pill" data-bs-target="#pill1">Pill 1</button>
  </li>
</ul>
```

---

## Offcanvas (Drawer)

```html
<!-- Trigger -->
<button class="btn btn-primary" data-bs-toggle="offcanvas" data-bs-target="#drawer">
  Abrir Drawer
</button>

<!-- Offcanvas -->
<div class="offcanvas offcanvas-start" id="drawer">
  <div class="offcanvas-header">
    <h5 class="offcanvas-title">Menu</h5>
    <button type="button" class="btn-close" data-bs-dismiss="offcanvas"></button>
  </div>
  <div class="offcanvas-body">
    Conteúdo aqui.
  </div>
</div>

<!-- Posições: offcanvas-start | offcanvas-end | offcanvas-top | offcanvas-bottom -->
```

---

## Utilitários de borda

```html
<!-- Bordas -->
<div class="border">Todas</div>
<div class="border-top">Topo</div>
<div class="border-end">Direita</div>
<div class="border-bottom">Base</div>
<div class="border-start">Esquerda</div>
<div class="border-0">Sem borda</div>

<!-- Cor da borda -->
<div class="border border-primary">
<div class="border border-danger">

<!-- Espessura -->
<div class="border border-1">
<div class="border border-3">
<div class="border border-5">

<!-- Border radius -->
<div class="rounded">          <!-- Todos os cantos -->
<div class="rounded-top">      <!-- Topo -->
<div class="rounded-end">      <!-- Direita -->
<div class="rounded-bottom">   <!-- Base -->
<div class="rounded-start">    <!-- Esquerda -->
<div class="rounded-circle">   <!-- Círculo -->
<div class="rounded-pill">     <!-- Pílula -->
<div class="rounded-0">        <!-- Sem raio -->

<!-- Tamanho do raio -->
<div class="rounded-1">  <!-- 0.2rem -->
<div class="rounded-3">  <!-- 0.5rem (padrão) -->
<div class="rounded-5">  <!-- 2rem -->
```

---

## Utilitários de sombra e posição

```html
<!-- Sombras -->
<div class="shadow-none">
<div class="shadow-sm">
<div class="shadow">
<div class="shadow-lg">

<!-- Position -->
<div class="position-static">
<div class="position-relative">
<div class="position-absolute">
<div class="position-fixed">
<div class="position-sticky top-0">

<!-- Atalhos de posicionamento -->
<div class="position-absolute top-0 start-0">    <!-- Canto sup esq -->
<div class="position-absolute top-0 end-0">      <!-- Canto sup dir -->
<div class="position-absolute bottom-0 start-0"> <!-- Canto inf esq -->
<div class="position-absolute bottom-0 end-0">   <!-- Canto inf dir -->
<div class="position-absolute top-50 start-50 translate-middle"> <!-- Centro -->
```

---

## Utilitários de tamanho

```html
<!-- Largura -->
<div class="w-25">  <!-- 25% -->
<div class="w-50">  <!-- 50% -->
<div class="w-75">  <!-- 75% -->
<div class="w-100"> <!-- 100% -->
<div class="w-auto"><!-- auto -->

<!-- Altura -->
<div class="h-25">
<div class="h-50">
<div class="h-75">
<div class="h-100">

<!-- Viewport -->
<div class="vw-100">  <!-- 100vw -->
<div class="vh-100">  <!-- 100vh -->
<div class="min-vw-100">
<div class="min-vh-100">

<!-- Max width -->
<div class="mw-100">  <!-- max-width: 100% -->
<div class="mh-100">  <!-- max-height: 100% -->
```

---

## Overflow e visibilidade

```html
<!-- Overflow -->
<div class="overflow-auto">
<div class="overflow-hidden">
<div class="overflow-visible">
<div class="overflow-scroll">
<div class="overflow-x-auto">
<div class="overflow-y-hidden">

<!-- Visibilidade (mantém espaço) -->
<div class="visible">
<div class="invisible">

<!-- Acessibilidade — visível apenas para leitores de tela -->
<span class="visually-hidden">Texto só para screen readers</span>
```

---

## Objeto (imagens)

```html
<!-- Object-fit -->
<img class="object-fit-contain" style="width: 200px; height: 150px;">
<img class="object-fit-cover" style="width: 200px; height: 150px;">
<img class="object-fit-fill">
<img class="object-fit-scale">
<img class="object-fit-none">

<!-- Imagem responsiva -->
<img class="img-fluid" src="...">

<!-- Thumbnail -->
<img class="img-thumbnail" src="...">

<!-- Rounded -->
<img class="rounded-circle" src="..." style="width: 80px; height: 80px;">
```

---

## Ratio (proporção fixa)

```html
<!-- Vídeo 16:9 -->
<div class="ratio ratio-16x9">
  <iframe src="https://www.youtube.com/embed/..."></iframe>
</div>

<!-- Proporções disponíveis -->
<div class="ratio ratio-1x1">
<div class="ratio ratio-4x3">
<div class="ratio ratio-16x9">
<div class="ratio ratio-21x9">

<!-- Custom -->
<div class="ratio" style="--bs-aspect-ratio: 75%;">  <!-- 4:3 manual -->
```

---

## Gap Utilities

```html
<div class="d-flex gap-1">  <!-- 4px -->
<div class="d-flex gap-2">  <!-- 8px -->
<div class="d-flex gap-3">  <!-- 16px -->
<div class="d-flex gap-4">  <!-- 24px -->
<div class="d-flex gap-5">  <!-- 48px -->

<!-- Grid gap -->
<div class="row g-2">  <!-- gap nas colunas do grid -->
<div class="row g-4 gx-5 gy-2"> <!-- horizontal / vertical separados -->
```

---

## Breakpoints em CSS customizado

```css
/* Mobile first — adicionar estilos a partir de md */
@media (min-width: 768px) { ... }  /* md */
@media (min-width: 992px) { ... }  /* lg */
@media (min-width: 1200px) { ... } /* xl */

/* Ou use variáveis do Bootstrap 5.2+ */
:root {
  --bs-primary: #0d6efd;
  --bs-primary-rgb: 13, 110, 253;
  --bs-border-radius: 0.375rem;
  --bs-border-radius-lg: 0.5rem;
  --bs-font-sans-serif: system-ui, -apple-system, sans-serif;
}
```

---
---

## Bootstrap 5.3 — Dark Theme

A partir do Bootstrap 5.3, o tema escuro é ativado com o atributo `data-bs-theme="dark"` no `<html>`. Classes como `bg-body`, `bg-dark`, `text-body-secondary`, `card`, `form-control`, `alert` e `table` adaptam-se automaticamente ao tema sem CSS customizado.

```html
<html lang="pt-BR" data-bs-theme="dark">
<body class="bg-body text-body-secondary">
```

### Cores de texto e fundo (dark mode)

No dark theme, as cores semânticas ganham variantes de contraste adequadas:

```html
<!-- Texto -->
<p class="text-body">Corpo (branco)</p>
<p class="text-body-secondary">Secundário (cinza médio)</p>
<p class="text-body-tertiary">Terciário (cinza escuro, bom para labels)</p>
<p class="text-light">Branco puro</p>

<!-- Fundo -->
<div class="bg-body">Fundo do body (cinza-ardósia ~#212529)</div>
<div class="bg-body-tertiary">Fundo terciário (mais escuro que body)</div>
<div class="bg-black">Preto puro (#000)</div>

<!-- Bordas com subtileza -->
<div class="border border-dark-subtle">Borda sutil (quase invisível)</div>
<div class="border border-danger-subtle">Borda de erro sutil</div>
<div class="border-top border-bottom border-dark-subtle">Separação vertical</div>
```

### Badges no dark theme

No Bootstrap 5.3, badges com fundo escuro usam `text-bg-*` para texto de alto contraste automático:

```html
<span class="badge text-bg-warning">Aviso (texto escuro)</span>
<span class="badge text-bg-danger">Erro</span>
<span class="badge text-bg-success">Sucesso</span>
```

### Navbar dark

```html
<nav class="navbar navbar-expand-lg navbar-dark bg-dark border-bottom border-dark-subtle px-3 py-2">
```

### Alertas

No dark theme, alerts ficam naturalmente escuros. Pode-se reforçar com bordas:

```html
<div class="alert alert-secondary border border-secondary">
```

### Cards

Cards adaptam-se ao tema escuro automaticamente — não é necessário customizar fundo:

```html
<div class="card">
  <div class="card-header">...</div>
  <div class="card-body">...</div>
</div>
```

### Tabelas

```html
<table class="table table-dark table-borderless align-middle">
```

### Custom CSS — regra de ouro

Custom CSS só deve existir para **funcionalidades que o Bootstrap não cobre nativamente**. Exemplos legítimos:

```css
/* Card selecionável (Bootstrap não tem componente equivalente) */
.template-check:checked + .template-card {
    border-color: var(--bs-warning) !important;
    box-shadow: 0 0 0 .125rem var(--bs-warning) inset;
}

/* Spinner HTMX (framework externo) */
.htmx-indicator.htmx-request {
    display: block !important;
}
```

**Não** usar CSS customizado para cores de fundo, bordas, fontes, raios, espaçamento — o Bootstrap 5.3 já oferece utilitários para todos esses.

### Espessura de borda

```html
<div class="border border-warning">Borda 1px padrão</div>
<div class="border border-warning border-2">Borda 2px</div>
<div class="border border-warning border-3">Borda 3px</div>
```

---

# Bootstrap Icons — Referência


Bootstrap Icons é uma biblioteca SVG com mais de 2.000 ícones gratuitos.

## Uso como `<i>` (font icon)

```html
<!-- Requer a inclusão do CSS acima -->
<i class="bi bi-{nome-do-icone}"></i>

<!-- Tamanho via fs- -->
<i class="bi bi-star fs-1"></i>   <!-- ~40px -->
<i class="bi bi-star fs-3"></i>   <!-- ~24px -->
<i class="bi bi-star fs-6"></i>   <!-- ~16px -->

<!-- Cor via text- -->
<i class="bi bi-heart text-danger"></i>
<i class="bi bi-check-circle text-success"></i>
<i class="bi bi-exclamation-triangle text-warning"></i>

<!-- Tamanho via style -->
<i class="bi bi-camera" style="font-size: 2rem;"></i>
```

## Ícones por categoria

### Interface / Ações comuns

| Ícone                     | Classe                          |
|---------------------------|---------------------------------|
| Buscar                    | `bi-search`                     |
| Fechar / X                | `bi-x` / `bi-x-circle`          |
| Confirmar / Check         | `bi-check` / `bi-check-circle`  |
| Mais / Plus               | `bi-plus` / `bi-plus-circle`    |
| Menos / Minus             | `bi-dash` / `bi-dash-circle`    |
| Editar / Caneta           | `bi-pencil` / `bi-pencil-square`|
| Excluir / Lixo            | `bi-trash` / `bi-trash3`        |
| Salvar                    | `bi-floppy` / `bi-save`         |
| Download                  | `bi-download`                   |
| Upload                    | `bi-upload`                     |
| Copiar                    | `bi-copy` / `bi-clipboard`      |
| Colar                     | `bi-clipboard-check`            |
| Compartilhar              | `bi-share` / `bi-share-fill`    |
| Filtrar                   | `bi-funnel` / `bi-filter`       |
| Ordenar                   | `bi-sort-down` / `bi-sort-up`   |
| Recarregar                | `bi-arrow-clockwise`            |
| Configurações             | `bi-gear` / `bi-sliders`        |
| Menu / Hamburger          | `bi-list`                       |
| Menu vertical (três pontos)| `bi-three-dots-vertical`       |
| Menu horizontal           | `bi-three-dots`                 |

### Setas e Navegação

| Ícone                     | Classe                          |
|---------------------------|---------------------------------|
| Seta para esquerda        | `bi-arrow-left`                 |
| Seta para direita         | `bi-arrow-right`                |
| Seta para cima            | `bi-arrow-up`                   |
| Seta para baixo           | `bi-arrow-down`                 |
| Chevron esquerda          | `bi-chevron-left`               |
| Chevron direita           | `bi-chevron-right`              |
| Chevron duplo             | `bi-chevron-double-right`       |
| Expandir / Colapsar       | `bi-chevron-down` / `bi-chevron-up` |
| Voltar                    | `bi-arrow-return-left`          |
| Casa / Home               | `bi-house` / `bi-house-fill`    |
| Link externo              | `bi-box-arrow-up-right`         |
| Expandir janela           | `bi-arrows-fullscreen`          |

### Comunicação

| Ícone                     | Classe                          |
|---------------------------|---------------------------------|
| Email / Envelope          | `bi-envelope` / `bi-envelope-fill`|
| Chat / Balão              | `bi-chat` / `bi-chat-dots`      |
| Sino / Notificação        | `bi-bell` / `bi-bell-fill`      |
| Telefone                  | `bi-telephone` / `bi-phone`     |
| WhatsApp                  | `bi-whatsapp`                   |
| Telegram                  | `bi-telegram`                   |

### Usuário / Perfil

| Ícone                     | Classe                          |
|---------------------------|---------------------------------|
| Pessoa                    | `bi-person` / `bi-person-fill`  |
| Pessoas / Grupo           | `bi-people` / `bi-people-fill`  |
| Perfil círculo            | `bi-person-circle`              |
| Login                     | `bi-box-arrow-in-right`         |
| Logout                    | `bi-box-arrow-right`            |
| Crachá / Badge            | `bi-person-badge`               |

### Arquivos e Documentos

| Ícone                     | Classe                          |
|---------------------------|---------------------------------|
| Arquivo genérico          | `bi-file` / `bi-file-fill`      |
| Arquivo texto             | `bi-file-text`                  |
| PDF                       | `bi-file-pdf`                   |
| Excel/Planilha            | `bi-file-spreadsheet`           |
| Código                    | `bi-file-code`                  |
| Pasta                     | `bi-folder` / `bi-folder-fill`  |
| Pasta aberta              | `bi-folder2-open`               |
| Anexo / Clipe             | `bi-paperclip`                  |

### Mídia

| Ícone                     | Classe                          |
|---------------------------|---------------------------------|
| Play                      | `bi-play` / `bi-play-circle`    |
| Pause                     | `bi-pause` / `bi-pause-circle`  |
| Stop                      | `bi-stop` / `bi-stop-circle`    |
| Avançar                   | `bi-skip-forward`               |
| Voltar                    | `bi-skip-backward`              |
| Volume                    | `bi-volume-up` / `bi-volume-mute`|
| Câmera                    | `bi-camera` / `bi-camera-video` |
| Imagem                    | `bi-image` / `bi-images`        |
| Microfone                 | `bi-mic` / `bi-mic-mute`        |
| Fone de ouvido            | `bi-headphones`                 |
| Música                    | `bi-music-note`                 |
| Vídeo                     | `bi-camera-video` / `bi-film`   |

### Status e Alertas

| Ícone                     | Classe                          |
|---------------------------|---------------------------------|
| Sucesso / Check           | `bi-check-circle`               |
| Erro / X                  | `bi-x-circle`                   |
| Alerta / Triângulo        | `bi-exclamation-triangle`       |
| Info / Círculo-i          | `bi-info-circle`                |
| Questão / Dúvida          | `bi-question-circle`            |
| Cadeado (fechado)         | `bi-lock` / `bi-lock-fill`      |
| Cadeado (aberto)          | `bi-unlock`                     |
| Escudo                    | `bi-shield` / `bi-shield-check` |
| Olho (visível)            | `bi-eye`                        |
| Olho (oculto)             | `bi-eye-slash`                  |

### Data e Tempo

| Ícone                     | Classe                          |
|---------------------------|---------------------------------|
| Calendário                | `bi-calendar`                   |
| Calendário evento         | `bi-calendar-event`             |
| Calendário check          | `bi-calendar-check`             |
| Relógio                   | `bi-clock`                      |
| Alarme                    | `bi-alarm`                      |
| Cronômetro                | `bi-stopwatch`                  |

### E-commerce e Financeiro

| Ícone                     | Classe                          |
|---------------------------|---------------------------------|
| Carrinho                  | `bi-cart` / `bi-cart-fill`      |
| Sacola                    | `bi-bag` / `bi-bag-fill`        |
| Tag / Etiqueta            | `bi-tag` / `bi-tags`            |
| Coração / Favorito        | `bi-heart` / `bi-heart-fill`    |
| Estrela                   | `bi-star` / `bi-star-fill`      |
| Moeda                     | `bi-currency-dollar`            |
| Cartão de crédito         | `bi-credit-card`                |

### Localização

| Ícone                     | Classe                          |
|---------------------------|---------------------------------|
| Mapa                      | `bi-map` / `bi-map-fill`        |
| Pin / Localização         | `bi-geo-alt` / `bi-geo-alt-fill`|
| Bússola                   | `bi-compass`                    |

### Tecnologia e Dev

| Ícone                     | Classe                          |
|---------------------------|---------------------------------|
| Código `<>`               | `bi-code` / `bi-code-slash`     |
| Terminal                  | `bi-terminal`                   |
| Bug                       | `bi-bug`                        |
| Database                  | `bi-database`                   |
| Servidor                  | `bi-server`                     |
| Cloud                     | `bi-cloud` / `bi-cloud-fill`    |
| Wi-Fi                     | `bi-wifi`                       |
| Bluetooth                 | `bi-bluetooth`                  |
| GitHub                    | `bi-github`                     |
| Git                       | `bi-git`                        |
| CPU                       | `bi-cpu`                        |
| Dispositivos              | `bi-pc-display` / `bi-laptop`   |

### Social Media

| Rede                | Classe                  |
|---------------------|-------------------------|
| Instagram           | `bi-instagram`          |
| Facebook            | `bi-facebook`           |
| Twitter / X         | `bi-twitter-x`          |
| LinkedIn            | `bi-linkedin`           |
| YouTube             | `bi-youtube`            |
| TikTok              | `bi-tiktok`             |
| WhatsApp            | `bi-whatsapp`           |
| Telegram            | `bi-telegram`           |
| GitHub              | `bi-github`             |
| Discord             | `bi-discord`            |
| Slack               | `bi-slack`              |

## Combinações práticas com Bootstrap 5

```html
<!-- Botão de ação com ícone -->
<button class="btn btn-success d-flex align-items-center gap-2">
  <i class="bi bi-check-circle-fill"></i>
  Confirmar
</button>

<!-- Badge com ícone -->
<span class="badge bg-danger d-inline-flex align-items-center gap-1">
  <i class="bi bi-bell-fill"></i> 3
</span>

<!-- Card com ícone de destaque -->
<div class="card text-center p-4">
  <i class="bi bi-rocket-takeoff fs-1 text-primary mb-3"></i>
  <h5>Lançamento</h5>
  <p class="text-muted">Descrição do recurso.</p>
</div>

<!-- Alert com ícone -->
<div class="alert alert-success d-flex align-items-center gap-2">
  <i class="bi bi-check-circle-fill fs-5"></i>
  <span>Operação realizada com sucesso!</span>
</div>

<!-- Input com ícone de busca -->
<div class="input-group">
  <span class="input-group-text">
    <i class="bi bi-search"></i>
  </span>
  <input type="text" class="form-control" placeholder="Buscar...">
</div>

<!-- Lista com ícones -->
<ul class="list-unstyled">
  <li class="d-flex align-items-center gap-2 mb-2">
    <i class="bi bi-check-circle text-success"></i>
    Item concluído
  </li>
  <li class="d-flex align-items-center gap-2 mb-2">
    <i class="bi bi-circle text-muted"></i>
    Item pendente
  </li>
</ul>

<!-- Nav com ícones -->
<ul class="nav flex-column">
  <li class="nav-item">
    <a class="nav-link d-flex align-items-center gap-2" href="#">
      <i class="bi bi-house-fill"></i> Home
    </a>
  </li>
  <li class="nav-item">
    <a class="nav-link d-flex align-items-center gap-2" href="#">
      <i class="bi bi-gear-fill"></i> Configurações
    </a>
  </li>
</ul>

<!-- Tabela com ícones de ação -->
<td>
  <button class="btn btn-sm btn-outline-primary me-1">
    <i class="bi bi-pencil"></i>
  </button>
  <button class="btn btn-sm btn-outline-danger">
    <i class="bi bi-trash"></i>
  </button>
</td>
```

## Links de referência

- Bootstrap 5 Docs: https://getbootstrap.com/docs/5.3/
- Bootstrap Icons: https://icons.getbootstrap.com/
- Busca de ícones: https://icons.getbootstrap.com/#icons
