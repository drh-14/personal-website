# Darren Hamilton — portfolio

A dependency-free, static one-page portfolio. Open `index.html` in a browser or publish the directory on any static host, keeping the relative file structure intact. The Résumé link opens `assets/resume.pdf` in a new tab; saving or downloading it is handled by the browser's PDF viewer.

## Personalization

Replace the clearly marked placeholder paragraph in the About Me section of `index.html` with Darren's own biography before publishing. The included résumé is a byte-for-byte copy of the supplied original; replace it only with an approved PDF.

## Theme

The site follows the device's light/dark preference by default, including changes while the page is open. The icon button selects the opposite theme and remembers that choice in local storage when available; otherwise it lasts for the current page. With JavaScript disabled the site still follows the device preference and the nonfunctional button stays hidden.

## Motion

The intro gently rises and fades in on load. Sections initially below the viewport animate once as they enter it; sections already visible stay still. Motion is skipped when reduced motion is requested, and active animations stop if that preference changes or their content receives focus. The page remains visible and usable without JavaScript or the required browser APIs.

## Checks

Run from the project directory with Python 3 and Node.js installed (no dependencies):

```sh
python3 -m unittest discover -s tests -v
node tests/theme.test.js
node tests/motion.test.js
```

The PDF identity test compares the bundled file with the original attachment at its supplied local path, which must be available to run that check. The JavaScript tests exercise system preference, explicit selection, persistence, invalid stored values and storage failure using small browser mocks. Motion tests cover viewport entry, once-only behavior, reduced motion, focus and unavailable or failing APIs.
