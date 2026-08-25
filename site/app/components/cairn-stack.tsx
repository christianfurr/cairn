import type { CSSProperties } from "react";

/**
 * The stacked-stone motif. Six stones, largest at the base, a blaze-painted
 * capstone at the top. Each stone is a layered CSS shape: an irregular
 * quadrant radius over a flat granite fill, with one hard cast shadow across
 * the whole silhouette.
 *
 * Every stone is present and stacked in the static render. Motion is added
 * on top by scroll-driven CSS in globals.css, never by JavaScript, so the
 * stack is complete with scripting disabled and still under reduced motion.
 */

type Stone = {
  /** Width as a share of the base stone. */
  width: string;
  /** Height as a multiple of the stack unit. */
  height: number;
  /** Horizontal drift, so the stack leans the way a real one does. */
  drift: string;
  shape: string;
  fill: string;
};

/** Index 0 is the base stone. Index 5 is the capstone. */
const STONES: Stone[] = [
  { width: "100%", height: 1, drift: "0%", shape: "stone-a", fill: "bg-granite-700" },
  { width: "84%", height: 0.84, drift: "7%", shape: "stone-c", fill: "bg-granite-600" },
  { width: "70%", height: 0.7, drift: "2%", shape: "stone-b", fill: "bg-granite-800" },
  { width: "56%", height: 0.58, drift: "11%", shape: "stone-e", fill: "bg-granite-500" },
  { width: "41%", height: 0.48, drift: "4%", shape: "stone-d", fill: "bg-granite-700" },
  { width: "26%", height: 0.38, drift: "9%", shape: "stone-b", fill: "bg-blaze" },
];

const RAIL_ANIMATION = [
  "rail-stone rail-stone-1",
  "rail-stone rail-stone-2",
  "rail-stone rail-stone-3",
  "rail-stone rail-stone-4",
  "rail-stone rail-stone-5",
  "rail-stone rail-stone-6",
];

export const CAIRN_STONE_COUNT = STONES.length;

type CairnStackProps = {
  /** How many stones are standing. 1 through 6. */
  count?: number;
  /** Size of the base stone. Everything else derives from it. */
  unit: string;
  /** Rail: each stone is driven by its own section's scroll timeline. */
  variant: "rail" | "mini";
  className?: string;
};

export function CairnStack({
  count = CAIRN_STONE_COUNT,
  unit,
  variant,
  className = "",
}: CairnStackProps) {
  const standing = STONES.slice(0, count);
  const cast = variant === "rail" ? "cairn-cast" : "cairn-cast-sm";

  return (
    <div
      aria-hidden="true"
      className={`flex flex-col-reverse items-start ${cast} ${className}`}
      style={{ width: unit, "--stone-unit": unit } as CSSProperties}
    >
      {standing.map((stone, i) => {
        const motion =
          variant === "rail"
            ? RAIL_ANIMATION[i]
            : i === standing.length - 1 && i > 0
              ? "stone-new"
              : "";
        return (
          <span
            key={i}
            className={`block shrink-0 ${stone.shape} ${stone.fill} ${motion}`}
            style={{
              width: stone.width,
              height: `calc(var(--stone-unit) * ${stone.height} * 0.42)`,
              marginLeft: stone.drift,
              marginBottom: `calc(var(--stone-unit) * -0.035)`,
            }}
          />
        );
      })}
    </div>
  );
}
