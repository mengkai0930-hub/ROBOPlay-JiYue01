package com.roboplay.jiyue;

/**
 * Theme-independent colors for ROBOPlay surfaces. Pixel values are ARGB and
 * are intentionally not resolved from OEM theme attributes, which may tint
 * widgets into unreadable combinations on a car head unit.
 */
public final class RoboPalette {
    private RoboPalette() {}

    public static final int BG = 0xFF040C16;
    public static final int TEXT = 0xFFF8FAFC;
    public static final int MUTED = 0xFFB7C6D8;
    public static final int ACCENT = 0xFF67E8F9;
    public static final int OK = 0xFF86EFAC;
    public static final int WARN = 0xFFFDE68A;
    public static final int ERR = 0xFFFCA5A5;
    public static final int STATUS_BG = 0xFF0F2B44;
    public static final int STATUS_STROKE = 0xFF227193;
    public static final int CHECK_BG = 0xFFFBBF24;
    public static final int CHECK_FG = 0xFF201400;
    public static final int DOWNLOAD_BG = 0xFF38BDF8;
    public static final int DOWNLOAD_FG = 0xFF041C2C;
    public static final int INSTALL_BG = 0xFF4ADE80;
    public static final int INSTALL_FG = 0xFF052E1A;
    public static final int NEUTRAL_BG = 0xFF334155;
    public static final int NEUTRAL_FG = 0xFFF1F5F9;
    public static final int DISABLED_BG = 0xFF1E293B;
    public static final int DISABLED_STROKE = 0xFF475569;
    public static final int DISABLED_TEXT = 0xFF94A3B8;
    public static final int WHITE = 0xFFFFFFFF;

    /** WCAG 2.x relative luminance of an opaque ARGB color. */
    public static double relativeLuminance(int color) {
        double r = channel(((color >> 16) & 0xFF) / 255.0);
        double g = channel(((color >> 8) & 0xFF) / 255.0);
        double b = channel((color & 0xFF) / 255.0);
        return 0.2126 * r + 0.7152 * g + 0.0722 * b;
    }

    private static double channel(double c) {
        return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
    }

    /** WCAG contrast ratio, order-independent; 1.0..21.0. */
    public static double contrast(int first, int second) {
        double a = relativeLuminance(first);
        double b = relativeLuminance(second);
        return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
    }
}
