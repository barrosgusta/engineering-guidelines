# SPDX-License-Identifier: MIT
import unittest

from check import link_errors, pr_errors


class Checks(unittest.TestCase):
    def test_conventions(self):
        for branch, title in [
            ("feat/42-new-feed", "feat(rss): preview articles"),
            ("release/0.7.0-beta.1", "chore(release): prepare v0.7.0-beta.1"),
            ("fix/width", "fix!: handle a missing setting"),
            ("dependabot/github_actions/some-action-4", "ci: bump some action"),
        ]:
            self.assertEqual([], list(pr_errors(branch, title)))
        self.assertEqual(2, len(list(pr_errors("Feature/Width", "change."))))

    def test_tracked_relative_links_and_images(self):
        paths = {"guide", "guide/a b.md", "hero.png"}
        body = """[read](a%20b.md#intro) [more](../guide)
![cover](../hero.png) [external](https://example.org)
<source srcset="../Hero.png"><img src="../hero.png">
[bad](../../hero.png)
`[sample](ignored.md)`
```
[code](ignored.md)
```"""
        self.assertEqual(["guide/doc.md:3 missing tracked path '../Hero.png'",
                          "guide/doc.md:4 missing tracked path '../../hero.png'"],
                         list(link_errors("guide/doc.md", body, paths)))
