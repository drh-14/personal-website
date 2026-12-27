import AppKit
import Foundation
import WebKit

// Read the public, rendered profile content rather than matching HTML source.
final class ProfileContent: NSObject, WKNavigationDelegate {
    let view = WKWebView(frame: NSRect(x: 0, y: 0, width: 1280, height: 900))

    func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) {
        view.evaluateJavaScript("""
            ({
                layout: { container: document.querySelector('#about > div').getBoundingClientRect().width, paragraphs: [...document.querySelectorAll('#about p')].map(p => p.getBoundingClientRect().width), experience: document.querySelector('#experience .description').getBoundingClientRect().width, overflow: document.documentElement.scrollWidth > innerWidth },
                hero: document.querySelector('.hero h1').innerText,
                biography: [...document.querySelectorAll('#about p')].map(p => p.innerText),
                education: {
                    school: document.querySelector('#education h3').innerText,
                    degree: document.querySelector('#education .meta').innerText,
                    date: document.querySelector('#education .date').innerText
                }
            })
            """) { value, error in
            do {
                if let error = error { throw error }
                let data = try JSONSerialization.data(withJSONObject: value ?? NSNull())
                print(String(decoding: data, as: UTF8.self))
                exit(0)
            } catch {
                fputs("\(error)\n", stderr)
                exit(1)
            }
        }
    }

    func webView(_ webView: WKWebView, didFail navigation: WKNavigation!, withError error: Error) {
        fputs("\(error)\n", stderr)
        exit(1)
    }
}

let app = NSApplication.shared
let profile = ProfileContent()
profile.view.navigationDelegate = profile
let url = URL(fileURLWithPath: CommandLine.arguments[1])
profile.view.loadFileURL(url, allowingReadAccessTo: url.deletingLastPathComponent())
RunLoop.main.run()
