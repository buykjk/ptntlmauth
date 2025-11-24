[![penterepTools](https://www.penterep.com/external/penterepToolsLogo.png)](https://www.penterep.com/)

# ptntlmauth

ptntlmauth is a tool for decoding server information from NTLM authentication. It allows generation of empty NTLM negotiation messages and decoding of received NTLM challenge responses.

## Installation
```
pip install ptntlmauth
```

## Add to PATH
If you cannot invoke the script in your terminal, its probably because its not in your PATH. Fix it by running commands below.

> Add to PATH for Bash
```bash
echo "export PATH=\"`python3 -m site --user-base`/bin:\$PATH\"" >> ~/.bashrc
source ~/.bashrc
```

> Add to PATH for ZSH
```bash
echo "export PATH=\"`python3 -m site --user-base`/bin:\$PATH\"" >> ~/.zshrc
source ~/.zshhrc
```

## Usage examples
```
$ ptntlmauth negotiate
TlRMTVNTUAABAAAABYIIoAAAAAAoAAAAAAAAACgAAAAAAAAAAAAAAA==

$ ptntlmauth decode "TlRMTVNTUAACAAAACgAKADgAAAAFgooCBqqVKFrKPCMAAAAAAAAAAEgASABCAAAABgOAJQAAAA9JAEkAUwAwADEAAgAKAEkASQBTADAAMQABAAoASQBJAFMAMAAxAAQACgBJAEkAUwAwADEAAwAKAEkASQBTADAAMQAHAAgAHwMI0VPy1QEAAAAA"
Target name: IIS01
NetBios domain name: IIS01
NetBios computer name: IIS01
DNS domain name: IIS01
DNS computer name: IIS01
DNS tree: None
OS version: 6.3.9600
```

## Options

```
positional arguments:
  {negotiate,decode}
    negotiate         Generate base64 encoded negotiate message
    decode            Decode base64 encoded NTLM challenge message

options:
  -h, --help          show this help message and exit
  -v, --version       print version
  -j, --json          use Penterep JSON output format
```

## Dependencies

```
ptlibs>=1.0.6
ntlm-auth
```

## Version History

* 1.0.0 - first public release as a master thesis project

## License

Copyright (c) 2024 Penterep Security s.r.o.

ptntlmauth is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

ptntlmauth is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with ptntlmauth. If not, see https://www.gnu.org/licenses/.

## Warning

You are only allowed to run the tool against the websites which
you have been given permission to pentest. We do not accept any
responsibility for any damage/harm that this application causes to your
computer, or your network. Penterep is not responsible for any illegal
or malicious use of this code. Be Ethical!