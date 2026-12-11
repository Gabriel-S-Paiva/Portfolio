<script lang="ts">
  import ThemeToggle from './ThemeToggle.svelte';
  import MobileMenu from './MobileMenu.svelte';
  import { navLinks, cvHref, cvFilename, isCurrent } from '../lib/nav-links';

  let { current = '/' }: { current?: string } = $props();

</script>

<nav class="sticky top-0 z-[45] bg-[color-mix(in_srgb,var(--bg)_85%,transparent)] backdrop-blur-md border-b border-[var(--line)]">
  <div class="max-w-[900px] mx-auto px-7 h-[60px] grid grid-cols-[1fr_auto] lg:grid-cols-[1fr_auto_1fr] items-center gap-4">
    <a href="/" class="flex items-baseline gap-2.5 no-underline whitespace-nowrap">
      <b class="t-label text-[var(--text)]">Gabriel Paiva</b><span class="hidden sm:inline t-caption text-[var(--dim)]">backend & infra</span>
    </a>

    <div class="hidden lg:flex gap-[22px] t-small font-medium">
      {#each navLinks as link}
        <a
          href={link.href}
          aria-current={isCurrent(link.href, current) ? 'page' : undefined}
          class="no-underline transition-colors hover:text-[var(--accent)] {isCurrent(link.href, current) ? 'text-[var(--text)] font-semibold' : 'text-[var(--dim)]'}"
        >
          {link.label}
        </a>
      {/each}
    </div>

    <div class="flex items-center justify-end gap-2">
      <div class="hidden lg:flex items-center gap-2">
        <a data-cv href={cvHref} download={cvFilename} class="ctl">CV</a>
        <button
          type="button"
          disabled
          title="Portuguese version coming soon"
          aria-label="Language: English (Portuguese coming soon)"
          class="ctl opacity-70 !cursor-not-allowed"
        >EN</button>
      </div>
      <ThemeToggle />
      <MobileMenu {current} />
    </div>
  </div>
</nav>
