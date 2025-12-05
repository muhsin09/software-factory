import os
import glob
import json
import google.generativeai as genai
from github import Github

# 1. Ayarlamalar
genai.configure(api_key=os.environ["GEMINI_API_KEY"])
g = Github(os.environ["GITHUB_TOKEN"])
repo = g.get_repo(os.environ["GITHUB_REPOSITORY"])

model = genai.GenerativeModel('gemini-1.5-pro-latest')

def process_spec_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 2. Gemini'ye Gönderilen Prompt
    prompt = f"""
    Sen kıdemli bir Teknik Proje Yöneticisisin (TPM).
    Aşağıdaki proje gereksinim dokümanını (Spec) analiz et.
    Bunu geliştiriciler için küçük, yönetilebilir, teknik ticketlara (issue) böl.
    
    Çıktıyı SADECE geçerli bir JSON listesi olarak ver. Format şöyle olsun:
    [
      {{
        "title": "Issue Başlığı (Örn: Create Login API)",
        "body": "Detaylı açıklama, Acceptance Criteria ve Teknik notlar...",
        "labels": ["backend", "feature"]
      }}
    ]

    Gereksinim Dokümanı:
    {content}
    """

    response = model.generate_content(prompt)
    
    # 3. JSON Temizleme ve İşleme
    try:
        # Markdown backtick'lerini temizle
        clean_json = response.text.replace('```json', '').replace('```', '').strip()
        tickets = json.loads(clean_json)
        
        # 4. GitHub'da Issue Açma
        for ticket in tickets:
            print(f"Oluşturuluyor: {ticket['title']}")
            repo.create_issue(
                title=ticket['title'],
                body=f"{ticket['body']}\n\n*Kaynak Spec: {filepath}*",
                labels=ticket.get('labels', [])
            )
            
    except Exception as e:
        print(f"Hata oluştu: {e}")

# Son değiştirilen dosyayı bul ve işle (Basitleştirilmiş mantık)
# Gerçek senaryoda git diff ile değişen dosyayı bulmak daha iyidir.
list_of_files = glob.glob('specs/approved/*.md')
if list_of_files:
    latest_file = max(list_of_files, key=os.path.getctime)
    print(f"İşlenen dosya: {latest_file}")
    process_spec_file(latest_file)
else:
    print("İşlenecek dosya bulunamadı.")