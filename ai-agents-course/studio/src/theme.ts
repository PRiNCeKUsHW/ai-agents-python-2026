// Course design system: "Agent Console". See COURSE_DESIGN_SYSTEM.md before changing anything here.
export const W = 1920;
export const H = 1080;

// "Paper" light theme (Modules 1-6): warm off-white page, dark ink, deeper accents for contrast
const PAPER = {
  ink: "#F7F4EC", // page
  ink2: "#EFEBE0",
  surface: "#FFFFFF",
  surface2: "#F4F1E8",
  line: "#DDD6C6",
  text: "#1E2330",
  muted: "#555D6E",
  faint: "#8C93A1",
  teal: "#0B8A68", // primary: the agent / success / "correct"
  amber: "#B86E00", // attention: highlights, warnings, numbers
  blue: "#2B66D1", // information, data flow
  violet: "#7347C9", // the model / LLM
  coral: "#CC3348", // errors, wrong answers
  code: "#FFFEFA", // code + terminal panels
  codeHead: "#F3EFE4",
  codeText: "#2A2F3A",
  shadow: "rgba(60,48,20,0.10)",
  codePrompt: "#0B8A68",
  codeOk: "#0B8A68",
  codeErr: "#CC3348",
  codeWarn: "#B86E00",
  codeMuted: "#555D6E",
  codeFaint: "#8C93A1",
  codeCmd: "#1E2330",
};

// One theme per module, chosen to fit what the module teaches (rule from 2026-11-17).
// Module 0 "Terminal Night": the dark look of a terminal and a GitHub page, because the module is
// about the terminal, virtual environments and Git. Green = success / the prompt, orange = Git.
const TERMINAL_NIGHT: typeof PAPER = {
  ink: "#0D1117",
  ink2: "#10161E",
  surface: "#161B22",
  surface2: "#1C2330",
  line: "#30363D",
  text: "#E6EDF3",
  muted: "#9DA7B3",
  faint: "#6E7681",
  teal: "#3FB950", // success, the shell prompt, "correct"
  amber: "#F0883E", // Git orange: highlights, commits, numbers
  blue: "#58A6FF", // information, paths, data flow
  violet: "#BC8CFF", // GitHub / remote
  coral: "#FF7B72", // errors, wrong answers
  code: "#0B0F14",
  codeHead: "#161B22",
  codeText: "#E6EDF3",
  shadow: "rgba(0,0,0,0.45)",
  codePrompt: "#3FB950",
  codeOk: "#3FB950",
  codeErr: "#FF7B72",
  codeWarn: "#F0883E",
  codeMuted: "#9DA7B3",
  codeFaint: "#6E7681",
  codeCmd: "#E6EDF3",
};

const SYNTAX_PAPER: Record<string, string> = {
  kw: "#A626A4",
  con: "#986801",
  str: "#3E8E3A",
  num: "#986801",
  com: "#8E929B",
  fn: "#2F6FE0",
  cls: "#B35C00",
  bi: "#0F7FA6",
  dec: "#D1453B",
  op: "#3B4252",
  pun: "#5A6070",
  "": "#2A2F3A",
};

const SYNTAX_NIGHT: Record<string, string> = {
  kw: "#FF7B72",
  con: "#79C0FF",
  str: "#A5D6FF",
  num: "#79C0FF",
  com: "#8B949E",
  fn: "#D2A8FF",
  cls: "#FFA657",
  bi: "#79C0FF",
  dec: "#FFA657",
  op: "#E6EDF3",
  pun: "#C9D1D9",
  "": "#E6EDF3",
};


// Module 1 "Python Notebook": a cool blue-white notebook page with Python's own colours (blue
// primary, yellow highlights) and dark navy code cells, because the module is pure Python.
// Differs from Paper (warm page, light code) and Terminal Night (dark page). Chosen 2026-11-18.
const PYTHON_NOTEBOOK: typeof PAPER = {
  ink: "#F3F6FB",
  ink2: "#E8EEF7",
  surface: "#FFFFFF",
  surface2: "#EEF3FA",
  line: "#CCD7E6",
  text: "#13233A",
  muted: "#4E5D75",
  faint: "#8794A8",
  teal: "#2B67B0", // Python blue: primary, the agent, "correct"
  amber: "#A97800", // Python yellow (deepened for contrast): highlights, numbers
  blue: "#0B7F9E", // information, data flow
  violet: "#6A46C0", // the model / LLM
  coral: "#C7354B", // errors, wrong answers
  code: "#14213A", // dark navy code cells and terminals
  codeHead: "#1C2C4A",
  codeText: "#E4ECF8",
  shadow: "rgba(20,45,90,0.12)",
  codePrompt: "#FFD43B",
  codeOk: "#8BE0A0",
  codeErr: "#FF8A9A",
  codeWarn: "#FFC266",
  codeMuted: "#A9B6CC",
  codeFaint: "#7083A3",
  codeCmd: "#FFFFFF",
};

const SYNTAX_PYNB: Record<string, string> = {
  kw: "#FFD43B",
  con: "#F5A97F",
  str: "#9FE0A2",
  num: "#F5A97F",
  com: "#7F8EA8",
  fn: "#7FB8FF",
  cls: "#FFD43B",
  bi: "#7DD3E8",
  dec: "#F38BA8",
  op: "#E4ECF8",
  pun: "#B8C4D8",
  "": "#E4ECF8",
};

// Module 7 "Blueprint": an engineering drawing (deep navy paper, white grid, cyan lines), because the
// module is about engineering agents to survive failures. Differs from Paper (light warm), Python
// Notebook (light cool) and Terminal Night (near-black). Chosen 2026-11-26.
const BLUEPRINT: typeof PAPER = {
  ink: "#0E2A47",
  ink2: "#0B2340",
  surface: "#12355A",
  surface2: "#173E66",
  line: "#2D5A86",
  text: "#EAF2FB",
  muted: "#A9C1DA",
  faint: "#7393B4",
  teal: "#5FD3F3", // cyan: primary, the agent, success
  amber: "#FFC857", // highlights, numbers, warnings
  blue: "#8DB8FF", // information, data flow
  violet: "#C3A6FF", // the model / LLM
  coral: "#FF7A7A", // errors, failures
  code: "#081C33",
  codeHead: "#0F2A4A",
  codeText: "#E6EEF8",
  shadow: "rgba(0,0,0,0.35)",
  codePrompt: "#5FD3F3",
  codeOk: "#7EE0A1",
  codeErr: "#FF8A8A",
  codeWarn: "#FFC857",
  codeMuted: "#A9C1DA",
  codeFaint: "#6F8DB0",
  codeCmd: "#FFFFFF",
};

const SYNTAX_BLUEPRINT: Record<string, string> = {
  kw: "#FF9EC7",
  con: "#FFC857",
  str: "#A8E6A1",
  num: "#FFC857",
  com: "#7F9BBD",
  fn: "#8DD8FF",
  cls: "#FFD98A",
  bi: "#8DB8FF",
  dec: "#FF9EC7",
  op: "#E6EEF8",
  pun: "#B7C8DC",
  "": "#E6EEF8",
};

// Module 8 "Switchboard": MCP plugs many tools into many apps through one standard, like an old
// telephone switchboard patching lines together. Deep aubergine page, lime "connected" primary,
// warm orange highlights, orchid for the model. Differs from every earlier theme (Paper, Agent
// Console, Terminal Night, Python Notebook, Blueprint). Chosen 2026-12-05.
const SWITCHBOARD: typeof PAPER = {
  ink: "#1D1428",
  ink2: "#170F21",
  surface: "#2A1D38",
  surface2: "#33244A",
  line: "#4E3B66",
  text: "#F5EFFB",
  muted: "#C4B5D8",
  faint: "#8F7EA8",
  teal: "#B6F25E", // lime: primary, connected, success
  amber: "#FFA94D", // orange: highlights, numbers, warnings
  blue: "#7FC8FF", // information, data flow, the protocol wire
  violet: "#E59BFF", // orchid: the model / LLM
  coral: "#FF6F7D", // errors, refused requests
  code: "#140D1D",
  codeHead: "#22172F",
  codeText: "#EFE7F7",
  shadow: "rgba(0,0,0,0.4)",
  codePrompt: "#B6F25E",
  codeOk: "#B6F25E",
  codeErr: "#FF8592",
  codeWarn: "#FFA94D",
  codeMuted: "#C4B5D8",
  codeFaint: "#8574A0",
  codeCmd: "#FFFFFF",
};

const SYNTAX_SWITCHBOARD: Record<string, string> = {
  kw: "#E59BFF",
  con: "#FFA94D",
  str: "#C8F08A",
  num: "#FFA94D",
  com: "#8F7EA8",
  fn: "#7FC8FF",
  cls: "#FFD27F",
  bi: "#9FD6FF",
  dec: "#FF8FB8",
  op: "#EFE7F7",
  pun: "#BFB0D2",
  "": "#EFE7F7",
};

export const THEMES: Record<number, { name: string; colors: typeof PAPER; syntax: Record<string, string> }> = {
  0: { name: "Terminal Night", colors: TERMINAL_NIGHT, syntax: SYNTAX_NIGHT },
  1: { name: "Python Notebook", colors: PYTHON_NOTEBOOK, syntax: SYNTAX_PYNB },
  7: { name: "Blueprint", colors: BLUEPRINT, syntax: SYNTAX_BLUEPRINT },
  8: { name: "Switchboard", colors: SWITCHBOARD, syntax: SYNTAX_SWITCHBOARD },
};
const DEFAULT_THEME = { name: "Paper", colors: PAPER, syntax: SYNTAX_PAPER };

// Live colours. Every component reads C / SYNTAX while rendering, so applyTheme() at the top of a
// composition switches the whole video.
export const C = { ...PAPER };
export const SYNTAX: Record<string, string> = { ...SYNTAX_PAPER };
export const applyTheme = (module: number) => {
  const t = THEMES[module] ?? DEFAULT_THEME;
  Object.assign(C, t.colors);
  Object.keys(SYNTAX).forEach((k) => delete SYNTAX[k]);
  Object.assign(SYNTAX, t.syntax);
  return t.name;
};

/** "#RRGGBB" + alpha -> rgba(), so tints follow the theme. */
export const alpha = (hex: string, a: number) =>
  `rgba(${parseInt(hex.slice(1, 3), 16)},${parseInt(hex.slice(3, 5), 16)},${parseInt(hex.slice(5, 7), 16)},${a})`;

export type Tone = "teal" | "amber" | "blue" | "violet" | "coral" | "muted";
export const tone = (t?: string) => (C as Record<string, string>)[t ?? "teal"] ?? C.teal;

export const FONT = "Inter, 'Inter Display', system-ui, sans-serif";
export const MONO = "'JetBrains Mono', 'DejaVu Sans Mono', monospace";

export const SAFE = { x: 96, top: 132, bottom: 950 }; // content box; header above, footer below
export const CONTENT_W = W - SAFE.x * 2;
