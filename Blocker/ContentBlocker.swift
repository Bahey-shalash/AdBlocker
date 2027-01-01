import Cocoa // without it linked, Safari can start this extension but never reach it

/// Safari asks this for the rules, compiles them, and applies them itself from then on.
final class ContentBlocker: NSObject, NSExtensionRequestHandling {
    func beginRequest(with context: NSExtensionContext) {
        Idle.begin()
        let item = NSExtensionItem()
        let list = Bundle.main.url(forResource: Switch.isOn ? "blockerList" : "off", withExtension: "json")
        item.attachments = [list.flatMap(NSItemProvider.init(contentsOf:))].compactMap { $0 }
        context.completeRequest(returningItems: [item]); Idle.end()
    }
}
