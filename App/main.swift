import AppKit
import SafariServices

/// A setup window: shows whether each part is on, opens Safari's settings, and quits when closed.
final class Setup: NSObject, NSApplicationDelegate, NSWindowDelegate {
    private let blocker = "local.adblocker.sites", youtube = "local.adblocker.youtube"
    private let allSites = NSTextField(labelWithString: "…"), video = NSTextField(labelWithString: "…")
    private var window: NSWindow!

    func applicationDidFinishLaunching(_: Notification) {
        let title = NSTextField(labelWithString: "Ad Blocker"); title.font = .systemFont(ofSize: 22, weight: .semibold)
        let note = NSTextField(wrappingLabelWithString: "Turn both on in Safari’s settings. For YouTube, also choose “Always Allow” on youtube.com. You can then close this window: it doesn’t need to stay open. The koala in Safari’s toolbar turns blocking on and off.")
        note.textColor = .secondaryLabelColor; note.preferredMaxLayoutWidth = 320; note.widthAnchor.constraint(equalToConstant: 320).isActive = true
        let grid = NSGridView(views: [[NSTextField(labelWithString: "Ads on all sites"), allSites], [NSTextField(labelWithString: "YouTube ads"), video]])
        grid.columnSpacing = 24
        let open = NSButton(title: "Open Safari Settings", target: self, action: #selector(openSettings)); open.keyEquivalent = "\r"
        let stack = NSStackView(views: [title, grid, note, open])
        stack.orientation = .vertical; stack.alignment = .leading; stack.spacing = 16
        stack.edgeInsets = NSEdgeInsets(top: 20, left: 24, bottom: 24, right: 24)
        stack.widthAnchor.constraint(equalToConstant: 368).isActive = true
        window = NSWindow(contentRect: .zero, styleMask: [.titled, .closable], backing: .buffered, defer: false)
        window.title = "Ad Blocker"; window.contentView = stack; window.isReleasedWhenClosed = false; window.isRestorable = false
        window.setContentSize(stack.fittingSize); window.center(); window.makeKeyAndOrderFront(nil); NSApp.activate()
        SFContentBlockerManager.reloadContentBlocker(withIdentifier: blocker) { NSLog("Rules for all sites: %@", $0?.localizedDescription ?? "loaded") }
        refresh()
    }
    func applicationDidBecomeActive(_: Notification) { refresh() }
    func applicationShouldTerminateAfterLastWindowClosed(_: NSApplication) -> Bool { true }

    // SafariServices is called on the main thread and answers on another one
    private func refresh() {
        SFContentBlockerManager.getStateOfContentBlocker(withIdentifier: blocker) { state, _ in
            let on = state?.isEnabled
            DispatchQueue.main.async { self.allSites.stringValue = Self.text(on) }
        }
        SFSafariExtensionManager.getStateOfSafariExtension(withIdentifier: youtube) { state, _ in
            let on = state?.isEnabled
            DispatchQueue.main.async { self.video.stringValue = Self.text(on) }
        }
    }
    private static func text(_ on: Bool?) -> String { on.map { $0 ? "On" : "Off" } ?? "Not found by Safari" }

    @objc private func openSettings() {
        SFSafariApplication.showPreferencesForExtension(withIdentifier: youtube) { _ in }
    }
}

let app = NSApplication.shared, setup = Setup()
app.delegate = setup
app.run()
