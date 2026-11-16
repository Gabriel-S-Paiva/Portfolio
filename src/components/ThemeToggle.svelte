<script lang="ts">
  import { onMount } from 'svelte';

  let theme = $state<'dark' | 'light'>('dark');

  function applyTheme(next: 'dark' | 'light') {
    theme = next;
    document.documentElement.setAttribute('data-theme', next);
  }

  function toggle() {
    const next = theme === 'dark' ? 'light' : 'dark';
    applyTheme(next);
    try { localStorage.setItem('theme', next); } catch {}
  }

  onMount(() => {
    // The inline script in Layout.astro already set data-theme; just sync state.
    theme = document.documentElement.getAttribute('data-theme') === 'light' ? 'light' : 'dark';
  });
</script>

<button
  type="button"
  class="ctl"
  onclick={toggle}
>
  {theme === 'dark' ? 'Dark' : 'Light'}
</button>