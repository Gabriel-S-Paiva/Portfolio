<script lang="ts">
  interface Props {
    title: string;
    date: string;
    role: string;
    awardBadge?: string | undefined;
    stack: string[];
    repoUrl?: string;
    /** Case study page; when set, the whole card links to it. */
    studyHref?: string;
    commit: string;
    shot: string;
    descriptionHtml?: string | undefined;
  }

  let {
    title, date, role, awardBadge, stack, repoUrl, studyHref, commit, shot,
    descriptionHtml = ''
  }: Props = $props();

  let cardEl: HTMLDivElement | undefined = $state();
  let previewEl: HTMLDivElement | undefined = $state();
  let hovering = $state(false);

  const titleId = `project-${title.toLowerCase().replace(/[^a-z0-9]+/g, '-')}`;
  const isImage = /\.(png|jpe?g|webp|avif|gif|svg)$/i.test(shot ?? '');

  // Preview position/tilt live outside Svelte state: they change every frame,
  // and re-rendering on each mousemove is what made the old version janky.
  const PREVIEW_W = 280;
  const OFFSET = 24;
  const MAX_TILT = 7;
  let target = { x: 0, y: 0, rx: 0, ry: 0 };
  let current = { x: 0, y: 0, rx: 0, ry: 0 };
  let raf = 0;
  let reduceMotion = false;

  // Move the preview under <body> so no ancestor transform/filter can
  // become the containing block for `position: fixed`.
  function portal(node: HTMLElement) {
    document.body.appendChild(node);
    return { destroy: () => node.remove() };
  }

  function place(clientX: number, clientY: number) {
    const h = previewEl?.offsetHeight ?? 180;
    let x = clientX + OFFSET;
    let y = clientY + OFFSET;
    if (x + PREVIEW_W > window.innerWidth - 12) x = clientX - OFFSET - PREVIEW_W;
    if (y + h > window.innerHeight - 12) y = window.innerHeight - 12 - h;
    target.x = Math.max(12, x);
    target.y = Math.max(12, y);
  }

  function tick() {
    const k = reduceMotion ? 1 : 0.2;
    current.x += (target.x - current.x) * k;
    current.y += (target.y - current.y) * k;
    current.rx += (target.rx - current.rx) * k;
    current.ry += (target.ry - current.ry) * k;
    if (previewEl) {
      previewEl.style.transform = `translate3d(${current.x}px, ${current.y}px, 0)`;
      const inner = previewEl.firstElementChild as HTMLElement | null;
      if (inner) inner.style.setProperty('--tilt', `rotateX(${current.rx}deg) rotateY(${current.ry}deg)`);
    }
    raf = requestAnimationFrame(tick);
  }

  function handleMove(e: MouseEvent) {
    if (!cardEl) return;
    const rect = cardEl.getBoundingClientRect();
    const px = (e.clientX - rect.left) / rect.width;
    const py = (e.clientY - rect.top) / rect.height;
    target.ry = reduceMotion ? 0 : (px - 0.5) * MAX_TILT * 2;
    target.rx = reduceMotion ? 0 : (0.5 - py) * MAX_TILT * 2;
    place(e.clientX, e.clientY);
  }

  function handleEnter(e: MouseEvent) {
    reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    place(e.clientX, e.clientY);
    // Start at the cursor so the preview does not fly in from the last card.
    current = { ...target };
    hovering = true;
    cancelAnimationFrame(raf);
    raf = requestAnimationFrame(tick);
  }

  function handleLeave() {
    hovering = false;
    target.rx = 0;
    target.ry = 0;
    // Keep the loop alive just long enough for the fade-out to finish.
    setTimeout(() => { if (!hovering) cancelAnimationFrame(raf); }, 250);
  }

  function onKey(e: KeyboardEvent) { if (e.key === 'Escape' && hovering) handleLeave(); }

  $effect(() => () => cancelAnimationFrame(raf));
</script>

<svelte:window onkeydown={onKey} />

<div
  bind:this={cardEl}
  onmousemove={handleMove}
  onmouseenter={handleEnter}
  onmouseleave={handleLeave}
  class="project-card card relative !p-6 mb-[var(--card-gap)]"
  class:has-study={!!studyHref}
  data-commit={commit}
  data-shot={shot}
  role="group"
  aria-labelledby="{titleId}"
>
  <div class="commit-msg commit-branch"></div>
  <div class="flex justify-between items-baseline mb-2.5 flex-wrap gap-2">
    <h3 id={titleId} class="node-anchor t-h3 text-[var(--text)] font-semibold">
      {#if studyHref}
        <!-- Stretched link: its ::after covers the card, so the whole card opens the case study. -->
        <a href={studyHref} class="card-link no-underline">{title}</a>
      {:else}
        {title}
      {/if}
    </h3>
    <span class="font-[family-name:var(--font-mono)] t-micro text-[var(--dim)]">{date}</span>
  </div>

  <div class="t-caption text-[var(--dim)] mb-3.5 flex flex-wrap items-center gap-x-4 gap-y-1">
    <span>{role}</span>
    {#if awardBadge}
      <span class="inline-flex items-center gap-2 text-[var(--text)] font-medium">
        <span class="ring" aria-hidden="true"></span>{awardBadge}
      </span>
    {/if}
  </div>

  {#if descriptionHtml}
    <div class="ring-ul prose-links text-[var(--dim)] t-small mb-4 [&_p]:mb-3 [&_li]:mb-1">
      {@html descriptionHtml}
    </div>
  {/if}

  <ul class="meta-list mb-3.5" aria-label="Stack">
    {#each stack as tag}
      <li>{tag}</li>
    {/each}
  </ul>

  <div class="flex flex-wrap gap-x-4 gap-y-1 text-sm">
    {#if studyHref}
      <span class="link" aria-hidden="true">Read the case study →</span>
    {/if}
    {#if repoUrl}
      <a href={repoUrl} target="_blank" rel="noopener" class="link above-card-link">
        GitHub Repository ↗
      </a>
    {/if}
  </div>
  <div class="t-micro text-[var(--dimmer)] mt-2.5 font-[family-name:var(--font-mono)]">
    {studyHref ? 'click to read the case study · hover to preview' : 'hover the card to preview the project'}
  </div>
</div>

{#if shot}
  <div
    use:portal
    bind:this={previewEl}
    aria-hidden="true"
    class="work-preview fixed top-0 left-0 z-50 pointer-events-none"
    class:is-visible={hovering}
    style="width: {PREVIEW_W}px; perspective: 800px;"
  >
    <div class="work-preview-inner rounded-[var(--radius-card)] border border-[var(--line)] overflow-hidden bg-[var(--surface)] aspect-[16/10]">
      {#if isImage}
        <img src={shot} alt="" class="w-full h-full object-cover object-center block" />
      {:else}
        <div class="h-full text-[var(--dim)] t-micro font-[family-name:var(--font-mono)] p-3 overflow-hidden">
          {shot}
        </div>
      {/if}
    </div>
  </div>
{/if}

<style>
  .work-preview { opacity: 0; transition: opacity 0.2s ease; will-change: transform, opacity; }
  .work-preview.is-visible { opacity: 1; }
  .work-preview-inner {
    transform: var(--tilt, none);
    scale: 0.94;
    transition: scale 0.25s cubic-bezier(0.16, 1, 0.3, 1);
    box-shadow: 0 18px 40px -12px rgb(0 0 0 / 0.6);
    transform-origin: center;
  }
  .work-preview.is-visible .work-preview-inner {
    scale: 1;
  }
  :global(.project-card) { transition: border-color 0.2s ease; }
  :global(.project-card:hover) { border-color: var(--accent); }
  .has-study { cursor: pointer; }
  .has-study:focus-within { border-color: var(--accent); }
  .card-link { color: inherit; }
  .card-link::after { content: ''; position: absolute; inset: 0; }
  .card-link:focus-visible { outline: none; }
  .has-study:has(.card-link:focus-visible) { outline: 2px solid var(--accent); outline-offset: 3px; }
  .has-study:hover .card-link { color: var(--accent); }
  /* Sit above the stretched link so the repo stays its own click target. */
  .above-card-link { position: relative; z-index: 1; }
  @media (hover: none) { .work-preview { display: none; } }
  @media (prefers-reduced-motion: reduce) {
    .work-preview, .work-preview-inner { transition: none; }
  }
</style>
