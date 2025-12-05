# 🤖 AI-Native Software Factory: The "Validator" Ops

![Build Status](https://img.shields.io/badge/Status-Autonomous-success)
![AI Model](https://img.shields.io/badge/AI%20Model-Gemini%201.5%20Pro-blue)
![Architecture](https://img.shields.io/badge/Architecture-GitOps-orange)

> **"Kod yazmayı bırakıp, yazılım yönetmeye..."**

Bu proje, geleneksel yazılım geliştirme süreçlerini tamamen otomatize eden, **AI-Native** (Yapay Zeka Yerlisi) bir çalışma alanıdır. Burada insan müdahalesi minimuma indirilmiş olup, benim rolüm "Geliştirici" değil, **"Doğrulayıcı" (Validator) ve Mimar**'dır.

## 🚀 Proje Felsefesi

Geleneksel döngüde bir insan; gereksinimi yazar, kodu yazar, testi yazar ve deploy eder.
**Bu fabrikada ise:**
1.  **Ben** ne istediğimi tarif ederim (Spec).
2.  **AI (Gemini)** bunu teknik iş paketlerine böler (PM).
3.  **AI (Agent)** kodu yazar ve PR açar (Developer).
4.  **Ben** sadece sonucu inceler ve onay butonuna basarım (Validator).

## 🛠️ Mimari ve İş Akışı

Sistem, **GitOps** prensipleri üzerine kuruludur. Her şey (dokümantasyon, görevler, kod) tek bir Git reposunda yaşar.


```mermaid
graph TD
    A["🧑‍💻 Ben (Mimar)"] -->|"1. Fikri Yaz"| B("specs/approved/*.md")
    B -->|"Trigger"| C{"GitHub Actions"}
    C -->|"2. Analiz Et"| D["🤖 Gemini AI (PM)"]
    D -->|"3. Ticket Oluştur"| E["GitHub Issues"]
    E -->|"4. Kodu Yaz"| F["🤖 AI Developer Agent"]
    F -->|"5. PR Aç"| G["Pull Request"]
    G -->|"6. İncele & Onayla"| A
    A -->|"7. Merge"| H["🚀 Production"]