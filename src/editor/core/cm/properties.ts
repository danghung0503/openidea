/**
 * `.properties`, `.ini`, `.env` and Godot resources, coloured like IntelliJ's Properties and
 * DotEnv highlighters: the key is KEYWORD, the first `=` or `:` is OPERATION_SIGN and the rest
 * of the line (with its continuation lines) is STRING, except `${…}` placeholders. The legacy mode finds the parts; its
 * own `def` and `quote` styles would read as a variable and plain text.
 */
import { StreamLanguage, type StreamParser } from "@codemirror/language";
import { properties } from "@codemirror/legacy-modes/mode/properties";
import { placeholderPieces, type PlaceholderPiece } from "./placeholders";

/** The legacy state with the one field read here, plus the line's separator. */
interface State {
  nextMultiline: boolean;
  separated: boolean;
}

// Values are read one character at a time: keep the pieces of the line being read.
let piecesOf = "";
let pieces: PlaceholderPiece[] = [];

function placeholderPieceAt(line: string, pos: number): PlaceholderPiece | undefined {
  if (line !== piecesOf) {
    piecesOf = line;
    pieces = placeholderPieces(line);
  }
  return pieces.find((p) => p.from === pos);
}

const parser: StreamParser<State> = {
  name: properties.name,
  startState: (indentUnit) => ({ ...(properties.startState!(indentUnit) as State), separated: false }),
  // CodeMirror skips `token` on empty lines; a blank line ends a continued value.
  blankLine(state) {
    state.nextMultiline = false;
  },
  token(stream, state) {
    if (stream.sol() && !state.nextMultiline) state.separated = false;
    const piece = state.separated ? placeholderPieceAt(stream.string, stream.pos) : undefined;
    if (piece) {
      // The legacy mode ends a continuation at the start of its line; it does not see this token.
      if (stream.sol()) state.nextMultiline = false;
      stream.pos = piece.to;
      return piece.style;
    }
    const style = properties.token(stream, state);
    // A backslash escapes the next character (`\:` in a key, `\\` at the end of a value): the
    // legacy mode reads one character at a time, so only an unpaired one continues the value.
    if ((style === "def" || style === "quote") && stream.string[stream.pos - 1] === "\\") stream.next();
    if (style === "def") return "keyword";
    if (style === "quote") return "string";
    // The legacy mode returns null only for `=` and `:`.
    if (style === null) {
      if (state.separated) return "string";
      state.separated = true;
      return "operator";
    }
    return style;
  },
};

export const propertiesLanguage = StreamLanguage.define(parser);
