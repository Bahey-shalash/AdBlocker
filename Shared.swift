import Foundation

/// The on/off state, shared by the two extensions.
enum Switch {
    private static let defaults = UserDefaults(suiteName: Bundle.main.object(forInfoDictionaryKey: "AppGroup") as? String)
    static var isOn: Bool {
        get { defaults?.object(forKey: "on") as? Bool ?? true }
        set { defaults?.set(newValue, forKey: "on") }
    }
}

/// Safari keeps an extension's process around after it has answered. These two have
/// nothing left to do by then, so they quit, and Safari starts them again when needed.
enum Idle {
    private static var quit: DispatchWorkItem?
    static func begin() { DispatchQueue.main.async { quit?.cancel() } }
    static func end() {
        DispatchQueue.main.async {
            quit?.cancel()
            let work = DispatchWorkItem { exit(0) }
            quit = work
            DispatchQueue.main.asyncAfter(deadline: .now() + 3, execute: work) // time for the answer to be read
        }
    }
}
