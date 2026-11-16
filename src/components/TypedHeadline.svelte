<script lang="ts">
  import { onMount } from 'svelte';

  type Segment = { text: string; emphasis?: boolean };
  let { segments, class: className = '', tag = 'h1' }: { segments: Segment[]; class?: string; tag?: string } = $props();

  let spans = $state<HTMLElement[]>([]);

  onMount(() => {
    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduced) return; // full text is already rendered server-side — leave it as-is

    // clear the server-rendered text, then type it back in
    spans.forEach(el => { if (el) el.textContent = ''; });

    let segIndex = 0, charIndex = 0;
    const step = () => {
      if (segIndex >= segments.length) return;
      const seg = segments[segIndex];
      charIndex++;
      spans[segIndex].textContent = seg.text.slice(0, charIndex);
      if (charIndex >= seg.text.length) { segIndex++; charIndex = 0; }
      setTimeout(step, 26);
    };
    step();
  });
</script>

<svelte:element this={tag} class={className}>
  <span class="sr-only">{segments.map((s) => s.text).join('')}</span>
  <span aria-hidden="true">
  {#each segments as seg, i}
    {#if seg.emphasis}
      <strong bind:this={spans[i]} class="font-semibold">{seg.text}</strong>
    {:else}
      <span bind:this={spans[i]}>{seg.text}</span>
    {/if}
  {/each}
  <span class="cursor">&nbsp;</span>
  </span>
</svelte:element>

<style>
  .cursor {
    display: inline-block;
    width: 0.5ch;
    background: var(--accent);
    animation: blink 1s step-end 5 1.5s;
  }
  @keyframes blink { 50% { opacity: 0; } }
  @media (prefers-reduced-motion: reduce) {
    .cursor { animation: none; }
  }
</style>