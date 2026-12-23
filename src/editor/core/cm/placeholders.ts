/**
 * Property placeholders `${key}` / `${key:default}` in configuration values (Spring's YAML and
 * `.properties`, Compose files, `.env`), coloured as in Java's `@Value("${key}")`: the key is a
 * reference to a property, not text. Defaults keep the value's own colour.
 */
import { StreamLanguage } from "@codemirror/language";
import { parseMixed, type Input, type SyntaxNodeRef } from "@lezer/common";

export interface PlaceholderPiece {
  from: number;
  to: number;
  style: "meta" | "propertyName" | "operator";
}

/** The delimiters and keys of the closed placeholders in `text`, nested ones included. `${{ … }}` is not one. */
export function placeholderPieces(text: string): PlaceholderPiece[] {
  const out: PlaceholderPiece[] = [];
  let open: PlaceholderPiece[] = [];
  /** One entry per open placeholder: whether its default value has started. */
  const stack: boolean[] = [];
  for (let i = 0; i < text.length;) {
    const start = /^\$\{(?!\{)/.test(text.slice(i, i + 3));
    const from = i;
    if (start) {
      stack.push(false);
      open.push({ from, to: (i += 2), style: "meta" });
    } else if (!stack.length) {
      i = text.indexOf("${", i + 1);
      if (i < 0) break;
    } else if (text[i] === "}") {
      open.push({ from, to: ++i, style: "meta" });
      stack.pop();
      if (!stack.length) {
        out.push(...open);
        open = [];
      }
    } else if (stack[stack.length - 1]) {
      i++;
    } else if (text[i] === ":") {
      open.push({ from, to: ++i, style: "operator" });
      stack[stack.length - 1] = true;
    } else {
      do i++;
      while (i < text.length && !/[:$}]/.test(text[i]!));
      open.push({ from, to: i, style: "propertyName" });
    }
  }
  return out;
}

/** Reads the pieces alone: the mount below leaves everything else out. */
const pieceParser = StreamLanguage.define({
  name: "placeholder",
  startState: () => ({}),
  token(stream) {
    if (stream.match("${") || stream.eat("}")) return "meta";
    if (stream.eat(":")) return "operator";
    if (!stream.match(/^[^:$}]+/)) stream.next();
    return "propertyName";
  },
}).parser;

const YAML_VALUES = new Set(["Literal", "QuotedLiteral", "BlockLiteralContent"]);

/** Mounts the placeholders of YAML values. */
export const yamlPlaceholders = parseMixed((ref: SyntaxNodeRef, input: Input) => {
  if (!YAML_VALUES.has(ref.name) || ref.node.parent?.name === "Key") return null;
  const overlay = placeholderPieces(input.read(ref.from, ref.to)).map((p) => ({
    from: ref.from + p.from,
    to: ref.from + p.to,
  }));
  return overlay.length ? { parser: pieceParser, overlay } : null;
});
