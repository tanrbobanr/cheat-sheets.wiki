## Specifications
Specifications are defined using the ABNF (augmented Backus-Naur form) as described in RFC 5234 \[[RFC5234](https://www.rfc-editor.org/rfc/rfc5234)\] and RFC 7405 \[[RFC7405](https://www.rfc-editor.org/rfc/rfc7405)\] and uses elements from the core rules (appendix B of [RFC 5234](https://www.rfc-editor.org/rfc/rfc5234)).
### `__htmllang__`
```
__htmllang__ = (%s"ar-SA" / %s"bn-BD" / %s"bn-IN" / %s"cs-CZ" / %s"da-DK" /
                %s"de-AT" / %s"de-CH" / %s"de-DE" / %s"el-GR" / %s"en-AU" /
                %s"en-CA" / %s"en-GB" / %s"en-IE" / %s"en-IN" / %s"en-NZ" /
                %s"en-US" / %s"en-ZA" / %s"es-AR" / %s"es-CL" / %s"es-CO" /
                %s"es-ES" / %s"es-MX" / %s"es-US" / %s"fi-FI" / %s"fr-BE" /
                %s"fr-CA" / %s"fr-CH" / %s"fr-FR" / %s"he-IL" / %s"hi-IN" /
                %s"hu-HU" / %s"id-ID" / %s"it-CH" / %s"it-IT" / %s"jp-JP" /
                %s"ko-KR" / %s"nl-BE" / %s"nl-NL" / %s"no-NO" / %s"pl-PL" /
                %s"pt-BR" / %s"pt-PT" / %s"ro-RO" / %s"ru-RU" / %s"sk-SK" /
                %s"sv-SE" / %s"ta-IN" / %s"ta-LK" / %s"th-TH" / %s"tr-TR" /
                %s"zh-CN" / %s"zh-HK" / %s"zh-TW"); CRLF
```
### `__htmllinktype__`
```
__htmllinktype__ = ("alternate" / "author" / "bookmark" / "cononical" / "dns-prefetch" /
                    "external" / "help" / "icon" / "license" / "manifest" / "me" /
                    "modulepreload" / "next" / "nofollow" / "noopener" / "noreferrer" /
                    "opener" / "pingback" / "preconnect" / "prefetch" / "preload" /
                    "prerender" / "prev" / "search" / "shortlink" / "stylesheet" /
                    "tag"); CRLF
```
### `__htmltarget__`
```
__htmltarget__ = "_self" / "_blank" / "_parent" / "_top"; CRLF
```
### `__mimetype__`
```
__mimetype__ = ; a mimetype from
                 https://www.iana.org/assignments/media-types/media-types.xhtml; CRLF
```
### `__mailto__`
```
__mailto__ = ; a valid mailto URI scheme as specified by RFC6068; CRLF
```
### `__tel__`
```
__tel__ = ; a valid tel URI scheme as specified by RFC3966; CRLF
```
### `__filename__`
```
__filename__ = *ALPHA "." *ALPHA; CRLF
```
### `__filepath__`
```
__filepath__ = *[*ALPHA "/"] __filename__; CRLF
```
### `__skype__`
```
__skype__ = "skype:" ((3DIGIT "-" 3DIGIT "-" 4DIGIT) / (*ALPHA)); CRLF
```
### `__webdomain__`
```
__webdomain__  = urischeme "://" [subdomain "."] domainname "."
                 topleveldomain ["/" *ALPHA]; CRLF
urischeme      = ; a valid URI scheme from
                   https://www.iana.org/assignments/uri-schemes/uri-schemes.xhtml CRLF
subdomain      = *ALPHA; CRLF
domainname     = *ALPHA; CRLF
topleveldomain = ; a valid top-level domain from https://www.iana.org/domains/root/db CRLF
```



---



## <p style="color:#D3B67B;font-weight:bold;">a [anchor]</p>
[MDN documentation](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/a)

Generally used to make a passage of text link to something.
```html
<a
    href     = "__webdomain__ / __mailto__ / __tel__ / __skype__"
    download = "__filename__"
    hreflang = "__htmllang__"
    ping     = "__webdomain__ *(SP __webdomain__)"
    rel      = "__htmllinktype__ *(SP __htmllinktype__)"
    target   = "__htmltarget__"
    type     = "__mimetype__"
    download
></a>
```
<details>
    <summary>Example</summary>
    <a href="https://github.com/tanrbobanr/cheat-sheets/wiki/HTML#a">Click me!</a>
</details>



---



## <p style="color:#D3B67B;font-weight:bold;">abbr [abbreviation]</p>
[MDN documentation](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/abbr)

Used to encapsulate an abbreviation. Title should be used for the expanded version or
definition of the abbreviation ONLY if including the deffinition within the content of
the page is not possible.
```html
<abbr title = "*ALPHA"></abbr>
```
<details>
    <summary>Example</summary>
    <abbr title="example title">Hover over me!</abbr>
</details>



---



## <p style="color:#D3B67B;font-weight:bold;">address [address]</p>
[MDN documentation](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/address)

Indicates that the enclosed HTML provides contact information for a person or people, or for an organization.
```html
<address></address>
```
<details>
    <summary>Example</summary>
    <address>Default styling is often italic</address>
</details>

