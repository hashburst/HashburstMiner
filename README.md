# HashburstMiner

## Release references

[HM1 hm1-foundation-7a2f0b3](https://github.com/hashburst/HashburstMiner/releases/tag/hm1-foundation-7a2f0b3) · [Node Installer v2.2.3](https://github.com/hashburst/node-installer/releases/tag/v2.2.3) · [Installation and verification](https://github.com/hashburst/node-installer/blob/v2.2.3/docs/operations/INSTALLER-v2.2.3-PRODUCTIVE.md)

Linux provisioning and running a mining session are separate operations. Installer v2.2.3 starts the HVM observer and Web3 after explicit activation. Mining stays off. Earlier v2.2.2 instructions apply only to isolated field tests.


HashburstMiner is a Fork of **[XMRig](https://github.com/xmrig)** that is a high performance, open source, cross platform RandomX, KawPow, CryptoNight and GhostRider unified CPU/GPU miner and RandomX benchmark. The HM1 release below targets Linux x86-64. Upstream platform support is broader.

## Mining backends
- **CPU** (x86/x64/ARMv7/ARMv8)
- **OpenCL** for AMD GPUs.
- **CUDA** for NVIDIA GPUs via external CUDA plugin.

## Download
* **[Signed HM1 Linux x86-64 distribution](https://github.com/hashburst/HashburstMiner/releases/tag/hm1-foundation-7a2f0b3)**
* **[All releases](https://github.com/hashburst/HashburstMiner/releases)**
* **[Build from source](https://HashburstMiner.com/docs/miner/build)**

## HM1 in a Full Node

The signed archive was built from `7a2f0b30b80aa301b2e40d214e11fc90926d57be`.
Use the pinned public key, signed payload and checksum set before extracting.
For Linux Lite check the x86-64 ABI and shared libraries listed in
`native-dependencies.txt`, including `libhwloc.so.15`. The tag identifies a
Linux build. Each workstation still needs a compatibility check.

[Node Installer](https://github.com/hashburst/node-installer) consumes the standalone
HM1 build with an approved worker and pool route. The current native adapter
maps RandomX to `rx/0`. Keep cpuminer Yescrypt, stock XMRig and other
RainbowMiner providers separate. Assign only one provider to a worker and
resource allocation at a time. The release grants no permission to start mining.

### Integrazione su Linux Lite

HM1 è il motore nativo derivato da XMRig. L'Installer verifica la distribuzione
firmata e il collegamento al worker. RainbowMiner gestisce un catalogo separato
di programmi. Per migrare un worker conserva il profilo precedente e verifica
algoritmo, pool, beneficiario, budget di risorse e quote accettate prima di
rimuovere la vecchia configurazione. Il supporto al mining è indipendente
dalla convalida HVM e dall'ammissione al ledger TEP.

## Usage
The preferred way to configure the miner is the JSON config file as it is more flexible and human friendly. Important options can be changed during runtime without miner restart by editing the config file or executing API.

## Historical upstream information

The HM1 Foundation build disables the native donation mechanism. The historical references below describe earlier configurations.
* Default donation to XMR Wallet: `48edfHu7V9Z84YzzMa6fUueoELZ9ZRXq9VetWzYGzKt52XU5xvqgzYnDK9URnRoJMk1j8nLwEVsaSWJ4fhdUyZijBGUicoD`
* XMRig Developers:
* **[XMrig](https://github.com/xmrig)**
* **[SChernykh](https://github.com/SChernykh)**

![HashburstMiner](https://github.com/user-attachments/assets/94bcc5da-0ff6-4705-882b-c2a6f6292ac8)
