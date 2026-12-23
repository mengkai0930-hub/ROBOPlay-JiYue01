package com.roboplay.jiyue;

public final class AdaptationCoreSelfTest {
    private static int passed;
    private static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError("FAIL " + name);
        passed++;
        System.out.println("PASS " + name);
    }
    public static void main(String[] args) {
        JiYueGeometry.Bounds full = JiYueGeometry.forDisplay(6480, 960);
        check(full.toString().equals("(2160,0,6480,960) 4320x960"), "6480x960 targets exactly screens 2+3");
        check(JiYueGeometry.isFullSixK(full), "full 6K recognized");
        check(full.left >= JiYueGeometry.PANEL_PX, "driver screen pixels untouched (x>=2160)");
        check(full.right == JiYueGeometry.FULL_RIGHT && full.height() == 960, "right edge and full height preserved");
        JiYueGeometry.Bounds wide = JiYueGeometry.forDisplay(7680, 960);
        check(wide.left == 2160 && wide.right == 6480, "wider canvas still capped at x=6480");
        for (int width : new int[]{2160, 2032, 2183}) {
            JiYueGeometry.Bounds one = JiYueGeometry.forDisplay(width, 960);
            check(one.left == 0 && one.right == width && one.width() == width && !JiYueGeometry.isFullSixK(one),
                    "single window " + width + " safely falls back");
        }
        JiYueGeometry.Bounds right = JiYueGeometry.forDisplay(4320, 960);
        check(right.left == 0 && right.width() == 4320 && !JiYueGeometry.isFullSixK(right),
                "logical 4320 panel fills safely without global offset");
        JiYueGeometry.Bounds guard = JiYueGeometry.forDisplay(-1, -2);
        check(guard.width() == 0 && guard.height() == 0, "invalid display shape cannot produce negative bounds");
        JiYueGeometry.Bounds shortPanel = JiYueGeometry.forDisplay(6480, 760);
        check(shortPanel.height() == 760, "display height is preserved");

        String h = "abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789";
        check(h.equals(UpdaterCore.lowerSha256(h.toUpperCase())), "checksum normalized lowercase");
        check(!UpdaterCore.isSha256("abc") && !UpdaterCore.isSha256(null), "malformed checksum rejected");
        String sums = "# comment\r\n" + h.toUpperCase() + " *ROBOPlay-JiYue01.apk\r\n" + "0".repeat(64) + "  other.apk\r\n";
        check(h.equals(UpdaterCore.listedSha256(sums, "ROBOPlay-JiYue01.apk")), "SHA256SUMS exact-name lookup with binary marker");
        check(UpdaterCore.listedSha256(sums, "ROBOPlay-JiYue01-other.apk") == null, "suffix asset name cannot reuse checksum");
        check(UpdaterCore.listedSha256("garbage", "a.apk") == null, "malformed sums rejected");
        check(UpdaterCore.isSafeApkName("ROBOPlay-JiYue01-0.4.6-roboplay01.2.apk"), "safe APK name accepted");
        check(!UpdaterCore.isSafeApkName("../evil.apk") && !UpdaterCore.isSafeApkName("a/b.apk") && !UpdaterCore.isSafeApkName("a.apk.exe"), "path traversal/extension tricks rejected");
        check(!UpdaterCore.isUpdate(46002, 46002) && UpdaterCore.isUpdate(46003, 46002), "versionCode must strictly increase");
        String base = UpdaterCore.WEB_ROOT + "/releases/download/v0.4.6-roboplay01.2/";
        check(UpdaterCore.isAllowedAssetUrl(base + "ROBOPlay-JiYue01-0.4.6-roboplay01.2.apk", "ROBOPlay-JiYue01-0.4.6-roboplay01.2.apk"), "own-release asset URL accepted");
        check(!UpdaterCore.isAllowedAssetUrl("https://github.com/mengkai0930-hub/DiPlay-JiYue01/releases/download/v/a.apk", "a.apk"), "DiPlay release URL rejected");
        check(!UpdaterCore.isAllowedAssetUrl("https://github.com/mengkai0930-hub/ZkPlay-JiYue01/releases/download/v/a.apk", "a.apk"), "old ZkPlay repo is not ROBOPlay update source");
        check("ROBOPlay".equals(UpdaterCore.PRODUCT), "renamed product identity");
        check(!UpdaterCore.isAllowedAssetUrl(base + "evil.apk", "good.apk"), "asset name/manifest mismatch rejected");

        // Car-photo regression: OEM tint made themed buttons near-white on white.
        // All updater colors are explicit and checked independently of Android.
        check(RoboPalette.contrast(RoboPalette.TEXT, RoboPalette.BG) >= 7.0, "body text contrast >= WCAG AAA");
        check(RoboPalette.contrast(RoboPalette.MUTED, RoboPalette.BG) >= 4.5, "secondary/footer text contrast >= 4.5:1");
        check(RoboPalette.contrast(RoboPalette.CHECK_FG, RoboPalette.CHECK_BG) >= 7.0, "check button dark-on-amber contrast >= 7:1");
        check(RoboPalette.contrast(RoboPalette.DOWNLOAD_FG, RoboPalette.DOWNLOAD_BG) >= 7.0, "download button dark-on-cyan contrast >= 7:1");
        check(RoboPalette.contrast(RoboPalette.INSTALL_FG, RoboPalette.INSTALL_BG) >= 7.0, "install button dark-on-green contrast >= 7:1");
        check(RoboPalette.contrast(RoboPalette.NEUTRAL_FG, RoboPalette.NEUTRAL_BG) >= 7.0, "neutral return button contrast >= 7:1");
        check(RoboPalette.contrast(RoboPalette.DISABLED_TEXT, RoboPalette.DISABLED_BG) >= 4.5, "disabled button label still readable >= 4.5:1");
        check(RoboPalette.contrast(RoboPalette.ACCENT, RoboPalette.STATUS_BG) >= 4.5, "default status text readable");
        check(RoboPalette.contrast(RoboPalette.OK, RoboPalette.STATUS_BG) >= 4.5, "success status text readable");
        check(RoboPalette.contrast(RoboPalette.WARN, RoboPalette.STATUS_BG) >= 7.0, "warning status text readable");
        check(RoboPalette.contrast(RoboPalette.ERR, RoboPalette.STATUS_BG) >= 4.5, "error status text readable");
        check(Math.abs(RoboPalette.contrast(RoboPalette.TEXT, RoboPalette.BG) - RoboPalette.contrast(RoboPalette.BG, RoboPalette.TEXT)) < 1e-9, "contrast ratio order independent");

        // Real-car 46005 regression: the update centre must fit the ACTUAL granted window.
        // 45 px = 30 dp at density 1.5; 1980 px = capped 1320 dp column at that density.
        final int padBase = 45, columnMax = 1980;
        check(ResponsiveLayout.outerPadding(0, padBase, columnMax) == padBase, "pre-layout window keeps base padding");
        check(ResponsiveLayout.outerPadding(-100, padBase, columnMax) == padBase, "invalid window width keeps base padding");
        check(ResponsiveLayout.outerPadding(720, padBase, columnMax) == padBase, "narrow granted window clipped to reachable padding");
        check(ResponsiveLayout.contentWidth(720, padBase) == 630, "narrow granted window leaves positive reachable content for all buttons");
        check(ResponsiveLayout.outerPadding(2160, padBase, columnMax) == 90 && ResponsiveLayout.contentWidth(2160, 90) == 1980, "single-screen width gets centered bounded column");
        check(ResponsiveLayout.outerPadding(4320, padBase, columnMax) == 1170 && ResponsiveLayout.contentWidth(4320, 1170) == 1980, "wide canvas uses symmetric outer margins instead of stretching");
        check(ResponsiveLayout.outerPadding(6480, padBase, columnMax) == 2250 && ResponsiveLayout.contentWidth(6480, 2250) == 1980, "6K full canvas keeps bounded column centered");
        check(ResponsiveLayout.contentWidth(2071, ResponsiveLayout.outerPadding(2071, padBase, columnMax)) <= columnMax, "odd-width rounding never exceeds max column");
        check(ResponsiveLayout.contentWidth(100, ResponsiveLayout.outerPadding(100, padBase, columnMax)) == 10, "tiny window keeps whatever reachable content remains");
        check(ResponsiveLayout.contentWidth(80, ResponsiveLayout.outerPadding(80, padBase, columnMax)) == 0, "degenerate window never creates negative content");
        check(ResponsiveLayout.contentWidth(0, padBase) == 0, "unmeasured window reports zero content");
        System.out.println("ALL PASS: " + passed + " assertions, 0 failures");
    }
}
