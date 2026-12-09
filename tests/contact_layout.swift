import AppKit
import Foundation
import WebKit

final class Layout: NSObject, WKNavigationDelegate {
    let view = WKWebView(frame: NSRect(x: 0, y: 0, width: 320, height: 900))
    var results = [[Any]]()

    func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) {
        measure(width: 320)
    }

    func webView(_ webView: WKWebView, didFail navigation: WKNavigation!, withError error: Error) {
        fputs("\(error)\n", stderr)
        exit(1)
    }

    func measure(width: CGFloat) {
        view.setFrameSize(NSSize(width: width, height: 900))
        view.evaluateJavaScript("""
            [...document.querySelectorAll('.contact-links a')].map(link => {
                const linkRect = link.getBoundingClientRect();
                const iconRect = link.querySelector('svg').getBoundingClientRect();
                return [linkRect.width, linkRect.height, iconRect.width, iconRect.height];
            })
            """) { value, error in
            if let error = error {
                fputs("\(error)\n", stderr)
                exit(1)
            }
            self.results.append(value as? [Any] ?? [])
            if width == 320 {
                self.measure(width: 1280)
            } else {
                do {
                    let data = try JSONSerialization.data(withJSONObject: self.results)
                    print(String(decoding: data, as: UTF8.self))
                    exit(0)
                } catch {
                    fputs("\(error)\n", stderr)
                    exit(1)
                }
            }
        }
    }
}

let app = NSApplication.shared
let layout = Layout()
layout.view.navigationDelegate = layout
let url = URL(fileURLWithPath: CommandLine.arguments[1])
layout.view.loadFileURL(url, allowingReadAccessTo: url.deletingLastPathComponent())
RunLoop.main.run()
