import { highlightTree, tagHighlighter, tags as t } from "@lezer/highlight";
import { describe, expect, it } from "vitest";
import { findLanguageDescription, loadSupport } from "./languages";
import { placeholderPieces } from "./placeholders";

const STYLES = tagHighlighter([
  { tag: t.keyword, class: "key" },
  { tag: t.propertyName, class: "ref" },
  { tag: t.meta, class: "brace" },
  { tag: t.operator, class: "op" },
  { tag: t.string, class: "string" },
  { tag: t.lineComment, class: "comment" },
]);

async function styled(name: string, path: string, source: string, only: string) {
  const support = await loadSupport(findLanguageDescription(name, path)!);
  const found: string[] = [];
  highlightTree(support!.language.parser.parse(source), STYLES, (from, to, style) => {
    if (style === only) found.push(source.slice(from, to));
  });
  return found;
}

const text = (source: string) => placeholderPieces(source).map((p) => source.slice(p.from, p.to));

describe("placeholderPieces", () => {
  it("finds keys and delimiters, nested in defaults and in keys", () => {
    expect(text("${DBSTUDIO_HOME:${user.home}/.dbstudio}")).toEqual([
      "${",
      "DBSTUDIO_HOME",
      ":",
      "${",
      "user.home",
      "}",
      "}",
    ]);
    expect(text("a ${x.${env}} b ${y:http://h:80}")).toEqual(["${", "x.", "${", "env", "}", "}", "${", "y", ":", "}"]);
  });

  it("leaves unclosed placeholders and GitHub expressions as text", () => {
    expect(text("${open")).toEqual([]);
    expect(text("${{ github.token }}")).toEqual([]);
    expect(text("costs $5 {a}")).toEqual([]);
  });
});

describe("configuration files", () => {
  const yaml = [
    "store:",
    "  # ${in.comment}",
    "  dir: ${DBSTUDIO_HOME:${user.home}/.dbstudio}",
    '  url: "jdbc:${db.host}/x"',
    "  keep-backups: 3",
    "  text: |",
    "    hello ${block.key:you}",
    "  last: end",
  ].join("\n");

  it("colours the references in YAML values and nothing else", async () => {
    expect(await styled("YAML", "/p/application.yml", yaml, "ref")).toEqual([
      "DBSTUDIO_HOME",
      "user.home",
      "db.host",
      "block.key",
    ]);
    expect(await styled("YAML", "/p/application.yml", yaml, "key")).toEqual([
      "store",
      "dir",
      "url",
      "keep-backups",
      "text",
      "last",
    ]);
    expect(await styled("YAML", "/p/application.yml", yaml, "comment")).toEqual(["# ${in.comment}"]);
  });

  it("colours the references in .properties values and keeps the rest a string", async () => {
    const source = "a.dir=${HOME_DIR:${user.home}/.app}\nb.${k}=v\nc=one \\\n${two}\nd=e\n";
    expect(await styled("Properties files", "/p/application.properties", source, "ref")).toEqual([
      "HOME_DIR",
      "user.home",
      "two",
    ]);
    const keys = await styled("Properties files", "/p/application.properties", source, "key");
    expect(keys.join("")).toBe("a.dirb.${k}cd");
    const strings = await styled("Properties files", "/p/application.properties", source, "string");
    expect(strings.join("")).toContain("/.app");
  });
});
