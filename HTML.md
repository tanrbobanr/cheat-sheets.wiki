# Specifications
Specifications are defined using the ABNF (augmented Backus-Naur form) as described in RFC 5234 \[[RFC5234](https://www.rfc-editor.org/rfc/rfc5234)\] and RFC 7405 \[[RFC7405](https://www.rfc-editor.org/rfc/rfc7405)\] and uses elements from the core rules (appendix B of [RFC 5234](https://www.rfc-editor.org/rfc/rfc5234)).
## __htmllang__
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
## __htmllinktype__
```
__htmllinktype__ = ("alternate" / "author" / "bookmark" / "cononical" / "dns-prefetch" /
                    "external" / "help" / "icon" / "license" / "manifest" / "me" /
                    "modulepreload" / "next" / "nofollow" / "noopener" / "noreferrer" /
                    "opener" / "pingback" / "preconnect" / "prefetch" / "preload" /
                    "prerender" / "prev" / "search" / "shortlink" / "stylesheet" /
                    "tag"); CRLF
```
## __htmltarget__
```
__htmltarget__ = "_self" / "_blank" / "_parent" / "_top"; CRLF
```
## __mimetype__
```
__mimetype__ = ; a mimetype from
                 https://www.iana.org/assignments/media-types/media-types.xhtml; CRLF
```
## __mailto__
```
__mailto__ = ; a valid mailto URI scheme as specified by RFC6068; CRLF
```
## __tel__
```
__tel__ = ; a valid tel URI scheme as specified by RFC3966; CRLF
```
## __filename__
```
__filename__ = *ALPHA "." *ALPHA; CRLF
```
## __filepath__
```
__filepath__ = *[*ALPHA "/"] __filename__; CRLF
```
## __skype__
```
__skype__ = "skype:" ((3DIGIT "-" 3DIGIT "-" 4DIGIT) / (*ALPHA)); CRLF
```
## __webdomain__
```
__webdomain__  = urischeme "://" [subdomain "."] domainname "."
                 topleveldomain ["/" *ALPHA]; CRLF
urischeme      = ; a valid URI scheme from
                   https://www.iana.org/assignments/uri-schemes/uri-schemes.xhtml CRLF
subdomain      = *ALPHA; CRLF
domainname     = *ALPHA; CRLF
topleveldomain = ; a valid top-level domain from https://www.iana.org/domains/root/db CRLF
```
## __rectcoord__
```
__rectcoord__ = x1 "," y1 "," x2 "," y2; CRLF
x1            = *DIGIT; CRLF
y1            = *DIGIT; CRLF
x2            = *DIGIT; CRLF
y2            = *DIGIT; CRLF
```
## __circlecoord__
```
__circlecoord__ = x "," y "," radius; CRLF
x               = *DIGIT; CRLF
y               = *DIGIT; CRLF
radius          = *DIGIT; CRLF
```
## __polycoord__
```
__polycoord__ = x "," y *["," xn "," yn]
x1            = *DIGIT
y1            = *DIGIT
xn            = *DIGIT
yn            = *DIGIT
```



# `a [`[anchor](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/a)`]`
Generally used to make a passage of text link to something.
```html
<a></a>
```
> <details>
>     <summary>Attributes</summary>
>     <ul>
>         <li>
>             <details>
>                 <summary>download=__filename__</summary>
>                 <p><em>Causes the browser to treat the linked URL as a download with the given filename.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>download</summary>
>                 <p><em>Causes the browser to treat the linked URL as a download with the filename being suggested by the browser from various sources.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>href=__webdomain__ / __mailto__ / __tel__ / __skype__</summary>
>                 <p><em>Used to define what is being linked to.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>hreflang=__htmllang__</summary>
>                 <p><em>Hints at the human language of the linked URL.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>ping=__webdomain__ *(SP __webdomain__)</summary>
>                 <p><em>A space-separated list of URLs. When the link is followed, the browser will send POST requests with the body PING to the URLs.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>rel=__htmllinktype__ *(SP __htmllinktype__)</summary>
>                 <p><em>The relationship of the linked URL as space-separated link types.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>target=__htmltarget__</summary>
>                 <p><em>Where to display the linked URL.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>type=__mimetype__</summary>
>                 <p><em>Hints at the linked URL's format with a MIME type.</em></p>
>             </details>
>         </li>
>     </ul>
> </details>



# `abbr [`[abbreviation](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/abbr)`]`
Used to encapsulate an abbreviation. Title should be used for the expanded version or
definition of the abbreviation ONLY if including the deffinition within the content of
the page is not possible.
```html
<abbr></abbr>
```
*The `title` global attribute is what is desplayed when the user hovers over the text.*



# `address [`[address](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/address)`]`

Indicates that the enclosed HTML provides contact information for a person or people, or for an organization.
```html
<address></address>
```



# `area [`[area](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/area)`]`
Defines an area inside an image map that has predefined clickable areas. An image map allows geometric areas on an image to be associated with hypertext link. This element is used only within a `<map>` element.
```html
<area>
```
> <details>
>     <summary>Attributes</summary>
>     <ul>
>         <li>
>             <details>
>                 <summary>alt="*ALPHA"</summary>
>                 <p><em>A text string alternative to display on browsers that do not display images.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>coords=__rectcoord__ / __circlecoord__ / __polycoord__</summary>
>                 <p><em>The coordinates and sizing of the area.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>download=__filename__</summary>
>                 <p><em>Causes the browser to treat the linked URL as a download with the given filename.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>download</summary>
>                 <p><em>Causes the browser to treat the linked URL as a download with the filename being suggested by the browser from various sources.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>href=__webdomain__ / __mailto__ / __tel__ / __skype__</summary>
>                 <p><em>Used to define what is being linked to.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>rel=__htmllinktype__ *(SP __htmllinktype__)</summary>
>                 <p><em>The relationship of the linked URL as space-separated link types.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>shape="rect" / "circle" / "poly" / "default"</summary>
>                 <p><em>Where to display the linked URL.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>target=__htmltarget__</summary>
>                 <p><em>Where to display the linked URL.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>hreflang=__htmllang__</summary>
>                 <p><em>Hints at the human language of the linked URL.</em></p>
>             </details>
>         </li>
>         <li>
>             <details>
>                 <summary>ping=__webdomain__ *(SP __webdomain__)</summary>
>                 <p><em>A space-separated list of URLs. When the link is followed, the browser will send POST requests with the body PING to the URLs.</em></p>
>             </details>
>         </li>
>     </ul>
> </details>