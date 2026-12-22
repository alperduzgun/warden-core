# GitHub Hesap Değiştirme

Bu projede iki GitHub hesabı kullanılıyor:

## Hesaplar
- **alperduzgun-dev**: İş/şirket hesabı (toptantr-dev organization'a erişim var)
- **alperduzgun**: Kişisel hesap

## Hesap Değiştirme

Global `gh-switch` komutu kullanılır:

```bash
# İş hesabına geç (toptantr-dev repoları için)
gh-switch dev

# Kişisel hesaba geç
gh-switch personal

# Mevcut hesabı göster
gh-switch
```

## Önemli Notlar

1. **PR Review/Comment İçin**: `alperduzgun-dev` hesabı kullanılmalı
2. **toptantr-dev repoları için**: Her zaman `gh-switch dev` ile dev hesabına geç
3. **Kişisel projeler için**: `gh-switch personal` kullan

## Otomatik Kullanım

Claude Code, GitHub işlemleri yapmadan önce şu kontrolü yapmalı:

```bash
# Mevcut hesabı kontrol et
gh auth status

# Gerekirse hesap değiştir
gh-switch dev
```

## Script Konumu
- Global script: `~/.local/bin/gh-switch`
- Proje local kopyası: `./gh-switch.sh`
