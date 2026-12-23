package com.roboplay.jiyue;

/** Pure layout arithmetic for the manual update centre; host-JVM testable. */
public final class ResponsiveLayout {
    private ResponsiveLayout() {}

    /**
     * Horizontal padding that centers a bounded content column inside the
     * ACTUAL window width. The column never assumes the physical 6K display or
     * a requested 4320 px task: narrow OEM windows keep only the base padding,
     * wide windows get extra equal margins instead of being stretched.
     *
     * @param windowWidthPx measured width of the ScrollView/root's window, or <=0 before layout
     * @param basePaddingPx minimum outer padding on each side
     * @param maxColumnPx maximum usable column width inside the outer horizontal padding
     */
    public static int outerPadding(int windowWidthPx, int basePaddingPx, int maxColumnPx) {
        int base = Math.max(0, basePaddingPx);
        int column = Math.max(0, maxColumnPx);
        if (windowWidthPx <= 0) return base;
        // Round the extra margin up so the usable column never exceeds maxColumnPx.
        int centered = Math.max(base, (windowWidthPx - column + 1) / 2);
        // Never let padding exceed half the window (which would leave negative content width).
        return Math.min(centered, windowWidthPx / 2);
    }

    /** Inner content width after both paddings for a positive viewport; never negative. */
    public static int contentWidth(int windowWidthPx, int outerPaddingPx) {
        if (windowWidthPx <= 0) return 0;
        return Math.max(0, windowWidthPx - 2 * Math.max(0, outerPaddingPx));
    }
}
