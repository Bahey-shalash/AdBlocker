// Draws the koala: app icon, and toolbar icons for on (open eyes) and off (crossed eyes).
// Both keep their colors: Safari tints a gray toolbar icon with the accent color.
// Usage: swift Icon/icon.swift <output folder>
import AppKit

var off = false
func color(_ hex: Int) -> NSColor {
    NSColor(srgbRed: CGFloat(hex >> 16 & 255) / 255, green: CGFloat(hex >> 8 & 255) / 255, blue: CGFloat(hex & 255) / 255, alpha: 1)
}
func oval(_ x: CGFloat, _ y: CGFloat, _ rx: CGFloat, _ ry: CGFloat, _ hex: Int) {
    color(hex).setFill(); NSBezierPath(ovalIn: NSRect(x: x - rx, y: y - ry, width: rx * 2, height: ry * 2)).fill()
}
func line(_ width: CGFloat, _ build: (NSBezierPath) -> Void) {
    let p = NSBezierPath(); build(p); p.lineWidth = width; p.lineCapStyle = .round; color(ink).setStroke(); p.stroke()
}
let fur = 0xA9B2C9, ear = 0xFFD3DE, ink = 0x231B3D, sides: [CGFloat] = [-1, 1]

/// The head in a 1000 x 1000 space. `small` has bigger eyes and fewer details, for the toolbar.
func koala(small: Bool) {
    for s in sides { oval(500 + s * 330, 690, 185, 185, fur); if !small { oval(500 + s * 330, 690, 110, 110, ear) } }
    oval(500, 440, 370, 370, fur)
    let r: CGFloat = small ? 109 : 92
    for s in sides {
        let x = 500 + s * 200, y: CGFloat = 530, d = r * 0.46
        oval(x, y, r, r, 0xFFFFFF)
        if off {
            line(r * 0.42) {
                $0.move(to: CGPoint(x: x - d, y: y - d)); $0.line(to: CGPoint(x: x + d, y: y + d))
                $0.move(to: CGPoint(x: x - d, y: y + d)); $0.line(to: CGPoint(x: x + d, y: y - d))
            }
        } else {
            let px = x - s * r * 0.12
            oval(px, y - r * 0.04, r * 0.62, r * 0.62, ink)
            if !small { oval(px + r * 0.2, y + r * 0.2, r * 0.2, r * 0.2, 0xFFFFFF) }
        }
    }
    oval(500, 390, 90, 130, 0x2A2440)
    line(small ? 50 : 28) {
        $0.move(to: CGPoint(x: 415, y: 205))
        if off { $0.line(to: CGPoint(x: 585, y: 205)) }
        else { $0.curve(to: CGPoint(x: 585, y: 205), controlPoint1: CGPoint(x: 449, y: 141), controlPoint2: CGPoint(x: 551, y: 141)) }
    }
}
func scaled(_ x: CGFloat, _ y: CGFloat, _ scale: CGFloat, _ draw: () -> Void) {
    NSGraphicsContext.saveGraphicsState()
    let t = NSAffineTransform(); t.translateX(by: x, yBy: y); t.scale(by: scale); t.concat(); draw()
    NSGraphicsContext.restoreGraphicsState()
}
/// App icon on Apple's 1024 grid
func tile(small: Bool) {
    NSGradient(starting: color(0xFFB59C), ending: color(0xEE6C5B))!.draw(in: NSBezierPath(roundedRect: NSRect(x: 100, y: 100, width: 824, height: 824), xRadius: 186, yRadius: 186), angle: -90)
    let k: CGFloat = small ? 0.72 : 0.64
    scaled(512 - 500 * k, 512 - 480 * k, k) { koala(small: small) }
}
func save(_ px: Int, _ space: CGFloat, _ name: String, _ draw: () -> Void) {
    let r = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: px, pixelsHigh: px, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
    NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: r)
    scaled(0, 0, CGFloat(px) / space, draw)
    try! r.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: CommandLine.arguments[1] + "/" + name))
}

try! FileManager.default.createDirectory(atPath: CommandLine.arguments[1] + "/AppIcon.iconset", withIntermediateDirectories: true)
for pt in [16, 32, 128, 256, 512] { for scale in [1, 2] {
    save(pt * scale, 1024, "AppIcon.iconset/icon_\(pt)x\(pt)\(scale == 2 ? "@2x" : "").png") { tile(small: pt * scale <= 32) }
} }
save(128, 1024, "icon-128.png") { tile(small: false) }
for px in [16, 32, 48, 64] { for state in [false, true] {
    off = state; save(px, 1000, "\(state ? "off" : "on")-\(px).png") { koala(small: true) }; off = false
} }
