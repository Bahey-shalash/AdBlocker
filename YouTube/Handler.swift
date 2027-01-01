import SafariServices

/// Gets the toolbar button's new state from switch.js and has Safari reload the rules for all sites.
final class Handler: NSObject, NSExtensionRequestHandling {
    func beginRequest(with context: NSExtensionContext) {
        Idle.begin()
        let item = context.inputItems.first as? NSExtensionItem
        let message = item?.userInfo?[SFExtensionMessageKey] as? [String: Any]
        guard let on = message?["on"] as? Bool else {
            context.completeRequest(returningItems: nil); Idle.end()
            return
        }
        Switch.isOn = on
        SFContentBlockerManager.reloadContentBlocker(withIdentifier: "local.adblocker.sites") { error in
            let reply = NSExtensionItem()
            reply.userInfo = [SFExtensionMessageKey: ["error": error?.localizedDescription ?? ""]]
            context.completeRequest(returningItems: [reply]); Idle.end()
        }
    }
}
