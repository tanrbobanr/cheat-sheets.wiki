<!-- 
===================================== SPECIFICATIONS =====================================
Specifications are defined using the ABNF (augmented Backus-Naur form) as described in RFC 5234 [RFC2234] and RFC 7405 [RFC7405] and uses elements from the core rules (appendix B of RFC 5234).

__htmllang__       = (%s"ar-SA" / %s"bn-BD" / %s"bn-IN" / %s"cs-CZ" / %s"da-DK" /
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

__htmllinktype__   = ("alternate" / "author" / "bookmark" / "cononical" / "dns-prefetch" /
                      "external" / "help" / "icon" / "license" / "manifest" / "me" /
                      "modulepreload" / "next" / "nofollow" / "noopener" / "noreferrer" /
                      "opener" / "pingback" / "preconnect" / "prefetch" / "preload" /
                      "prerender" / "prev" / "search" / "shortlink" / "stylesheet" /
                      "tag"); CRLF

__htmltarget__     = "_self" / "_blank" / "_parent" / "_top"; CRLF

__mimetype__   = ; a mimetype from
                   https://www.iana.org/assignments/media-types/media-types.xhtml; CRLF

__mailto__     = ; a valid mailto URI scheme as specified by RFC6068; CRLF

__tel__        = ; a valid tel URI scheme as specified by RFC3966; CRLF

__filepath__   = *[*ALPHA "/"] __filename__; CRLF

__filename__   = *ALPHA "." *ALPHA; CRLF

__skype__      = "skype:" ((3DIGIT "-" 3DIGIT "-" 4DIGIT) / (*ALPHA)); CRLF

__webdomain__  = urischeme "://" [subdomain "."] domainname "."
                 topleveldomain ["/" *ALPHA]; CRLF
urischeme      = ; a valid URI scheme from
                   https://www.iana.org/assignments/uri-schemes/uri-schemes.xhtml CRLF
subdomain      = *ALPHA; CRLF
domainname     = *ALPHA; CRLF
topleveldomain = ; a valid top-level domain from https://www.iana.org/domains/root/db CRLF
==========================================================================================
-->


<a
    href     = "__webdomain__ / __mailto__ / __tel__ / __skype__"
    download = "__filename__"
    hreflang = "__htmllang__"
    ping     = "__webdomain__ *(SP __webdomain__)"
    rel      = "__htmllinktype__ *(SP __htmllinktype__)"
    target   = "__htmltarget__"
    type     = "__mimetype__"
    download
></a><!-- 
https://developer.mozilla.org/en-US/docs/Web/HTML/Element/a

Generally used to make a passage of text link to something.
-->

<abbr
    title = "*ALPHA"
></abbr><!--
https://developer.mozilla.org/en-US/docs/Web/HTML/Element/abbr

Used to encapsulate an abbreviation. Title should be used for the expanded version or
definition of the abbreviation ONLY if including the deffinition within the content of
the page is not possible.
-->

