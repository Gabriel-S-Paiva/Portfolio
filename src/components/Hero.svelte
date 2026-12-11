<script lang="ts">
  import TypedHeadline from './TypedHeadline.svelte';
  import ScrollCue from './ScrollCue.svelte';
  import StatusPanel from './StatusPanel.svelte';
  import { cvHref, cvFilename } from '../lib/nav-links';

  // Emphasis renders as bold, never as a colour (design rule: no highlight colour in prose).
  const headlineSegments = [
    { text: 'I build ' },
    { text: 'backend systems', emphasis: true },
    { text: ' & self-hosted infrastructure.' },
  ];

  const links = [
    { href: '#work', label: 'See my work' },
    { href: '#contact', label: 'Get in touch' },
    { href: 'https://github.com/Gabriel-S-Paiva', label: 'GitHub ↗', external: true },
    { href: 'https://linkedin.com/in/gabriel-s-paiva', label: 'LinkedIn ↗', external: true },
  ];
</script>

<!-- Mirrors the CV header: top bar, hairline, two-line name, profile, links row, hairline. -->
<section aria-label="Introduction" class="min-h-[calc(100svh-3.75rem)] flex flex-col justify-center pt-10 pb-[120px] max-w-[900px] mx-auto px-7">
  <div class="flex items-center justify-between gap-4 pb-3">
    <span class="t-label text-[var(--text)]">Portfolio</span>
    <span class="flex items-center gap-2.5">
      <span class="dots" aria-hidden="true"><span></span><span></span></span>
      <span class="t-label text-[var(--text)]">Backend & Infrastructure</span>
    </span>
  </div>
  <hr class="hairline" />

  <h1 class="t-display text-[var(--text)] mt-6 mb-6">Gabriel<br />Paiva</h1>

  <div class="grid gap-8 lg:grid-cols-[minmax(0,1fr)_320px] lg:gap-10 lg:items-start">
    <div>
      <TypedHeadline
        tag="p"
        segments={headlineSegments}
        class="text-[length:var(--text-lead)] leading-[1.45] text-[var(--text)] mb-4 min-h-[1.45em]"
      />
      <p class="t-small text-[var(--dim)] max-w-[560px] mb-6">
        Web Information Systems and Technologies student at ESMAD / Politécnico do Porto. Winner of 4 coding competitions & hackathons, focused on REST APIs, backend architecture, and self-hosting services on a repurposed laptop in my home.
      </p>
      <nav aria-label="Quick links" class="flex flex-wrap gap-x-4 gap-y-2">
        {#each links as l}
          <a
            href={l.href}
            class="link t-small"
            target={l.external ? '_blank' : undefined}
            rel={l.external ? 'noopener' : undefined}
          >{l.label}</a>
        {/each}
        <a data-cv href={cvHref} download={cvFilename} class="link t-small">CV ↓</a>
      </nav>
    </div>
    <StatusPanel />
  </div>

  <hr class="hairline mt-8" />
</section>

<ScrollCue target="about" />
