## Kedi testing repo

```sh
curl -s https://kedi.repo.mandrusia.tech/kedi-testing.asc | sudo gpg --import
sudo pisi add-repo kedi-testing https://kedi.repo.mandrusia.tech/pisi-index.xml.xz
```

Testing packages on top of the official `kedi` repo. Signed, key `26F1 618E 90DC 0113 3A64 F99C 4BD6 77F1 FFFD 2031`.

![Kedi GNU/Linux](static/kedi-logo-white.png)

# Kedi GNU/Linux

> **English** | [Türkçe](#türkçe)

OpenRC-based fork of Pisi GNU/Linux with a simple PID 1 and an LXQt desktop aimed at older, low-end hardware.

---

## English

### Overview

* **System:** OpenRC init (`PID 1`) paired with LXQt for low-spec hardware.
* **This Repository:** Contains only the package recipes (`pspec.xml`, `actions.py`) added or modified from Pisi Linux for `repo.kedilinux.org`.
* **Upstream Packages:** The binary repository mirrors `stable2.pisilinux.org`. Unmodified upstream recipes live in [`pisilinux/main`](https://github.com/pisilinux/main) and [`pisilinux/core`](https://github.com/pisilinux/core).

### Getting Started

* **Download ISOs:** Grab stable Base or graphical LXQt images from [`iso.kedilinux.org`](https://iso.kedilinux.org).
* **Repository Setup:** Import `kedi.asc` into your root keyring before using `repo.kedilinux.org`.
* **Bug Reports:** Kedi GNU/Linux is still a young project—report bugs in the [Issues](../../issues) tab.

---

<a id="türkçe"></a>

## Türkçe

### Genel Bakış

* **Sistem:** Eski ve düşük donanımlı bilgisayarları hedefleyen, basit bir `PID 1` (OpenRC) ve LXQt masaüstü sunan Pisi GNU/Linux çatalı.
* **Bu Depo:** Yalnızca Pisi Linux'tan eklenmiş veya modifiye edilmiş paketlerin tariflerini (`pspec.xml`, `actions.py`) içerir (`repo.kedilinux.org`).
* **Üst Kaynak Paketler:** İkili depo `stable2.pisilinux.org` yansımasını içerir. Değiştirilmemiş paket tarifleri [`pisilinux/main`](https://github.com/pisilinux/main) ve [`pisilinux/core`](https://github.com/pisilinux/core) depolarındadır.

### Başlangıç

* **ISO İndirme:** Kararlı Base veya grafiksel kurulumlu LXQt kalıplarını [`iso.kedilinux.org`](https://iso.kedilinux.org) adresinden indirebilirsiniz.
* **Depo Kullanımı:** `repo.kedilinux.org` deposunu kullanmadan önce `kedi.asc` anahtarını `root` anahtarlığına aktarın.
* **Hata Bildirimi:** Kedi GNU/Linux henüz genç bir projedir; karşılaştığınız sorunları [Issues](../../issues) sekmesinden bildirebilirsiniz.
