import { Terminal } from '@xterm/xterm';
import { FitAddon } from '@xterm/addon-fit';

// Expose the constructors for the existing terminal page script.
window.Terminal = Terminal;
window.FitAddon = { FitAddon };
