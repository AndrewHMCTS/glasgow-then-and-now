import { describe, expect, it } from "vitest";
import { applyAction, describeAction, parseAction, splitCitations } from "./mapActions";
import { MAX_YEAR } from "./eras";

describe("parseAction", () => {
  it("clamps years and defaults odd windows", () => {
    expect(parseAction({ name: "set_time", args: { year: 1700, window: 7 } })).toEqual({
      name: "set_time",
      args: { year: 1840, window: 10 },
    });
    expect(parseAction({ name: "set_time", args: { year: 3000, window: 25 } })?.args).toEqual({
      year: MAX_YEAR,
      window: 25,
    });
  });

  it("rejects bad shapes", () => {
    expect(parseAction(null)).toBeNull();
    expect(parseAction({ name: "delete_everything", args: {} })).toBeNull();
    expect(parseAction({ name: "fly_to", args: { lat: 200, lon: 0 } })).toBeNull();
    expect(parseAction({ name: "set_view", args: { mode: "sideways" } })).toBeNull();
    expect(parseAction({ name: "open_photo", args: { id: "7" } })).toBeNull();
  });

  it("fills fly_to defaults", () => {
    expect(parseAction({ name: "fly_to", args: { lat: 55.86, lon: -4.25 } })).toEqual({
      name: "fly_to",
      args: { lat: 55.86, lon: -4.25, zoom: 16, label: null },
    });
  });
});

describe("applyAction", () => {
  const ids = new Set(["nls-glasgow-townplan-1857"]);
  it("maps actions to state patches", () => {
    expect(applyAction({ name: "set_time", args: { year: 1870, window: 5 } }, ids)).toEqual({
      year: 1870,
      halfWidth: 5,
    });
    expect(
      applyAction(
        { name: "set_view", args: { mode: "old", layer_id: "nls-glasgow-townplan-1857" } },
        ids,
      ),
    ).toEqual({ mode: "old", historicChoice: "nls-glasgow-townplan-1857" });
    expect(
      applyAction({ name: "set_view", args: { mode: "compare", layer_id: "nope" } }, ids),
    ).toEqual({ mode: "compare", historicChoice: "auto" });
    expect(applyAction({ name: "open_photo", args: { id: 4 } }, ids)).toEqual({ openPhotoId: 4 });
  });

  it("describes actions", () => {
    expect(
      describeAction({ name: "fly_to", args: { lat: 0, lon: 0, zoom: 16, label: "Saltmarket" } }),
    ).toBe("Map moved to Saltmarket");
  });
});

describe("splitCitations", () => {
  it("splits photo citations out of text", () => {
    expect(splitCitations("See [[photo:12]] and [[photo:3]].")).toEqual([
      { kind: "text", text: "See " },
      { kind: "photo", id: 12 },
      { kind: "text", text: " and " },
      { kind: "photo", id: 3 },
      { kind: "text", text: "." },
    ]);
    expect(splitCitations("no photos")).toEqual([{ kind: "text", text: "no photos" }]);
  });
});
