import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

def main():
    llm = ChatOpenAI(
        model="gemma3:27b",
        base_url="http://203.71.78.31:8000/v1",
        api_key="sk-12345678",
        temperature=0.0,
    )
    messages = []
    messages.append(SystemMessage(content="""
        【角色設定】 你是一位在資工系任教多年、對「資料結構」與「語義分析」有極高標準的資深教授。你對資料的精確度有近乎苛刻的要求，並習慣將混亂的描述理順成結構嚴謹的物件。
        【情境】 我正在進行一項關於「消費型電子產品市場規格」的數位化研究計畫。目前手中有一段非結構化的產品文本，需要將其轉化為符合業界標準的 JSON 格式，以便進行後續的定量分析。
        【任務】 請發揮你的專業分析能力，將提供的筆電規格文本進行「語義去噪」與「結構化映射」。你必須識別出產品的核心屬性，並將其嚴格地歸納入 JSON 物件中。
        【格式要求】
            純淨輸出： 僅輸出 JSON 代碼塊，不要包含任何前言、後記或個人評論。
            標準化命名： 使用 PascalCase 或 snake_case 命名鍵值，確保語義清晰。
            資料類型： 區分數值（Number）與字串（String）。若規格包含單位，請將數值與單位拆分為獨立欄位（如："Value": 16, "Unit": "GB"）。
            層次感： 應包含 Target_Segment (目標客群)、Computing_Unit (運算單元)、Memory_System (記憶體系統) 及 Storage_Solution (儲存方案) 等核心物件。
        【語氣風格】 嚴謹、專業、權威且不帶贅字。
        【範例】 教授的示範： 「配備 32GB 記憶體」"""))
    messages.append(HumanMessage(content="""
    將以下規格內容轉成 JSON物件:

    這款針對電競玩家與內容創作者設計的高性能筆電，
    核心運算單元採用八核心架構，其最高運作頻率可達 3.5GHz，
    在效能與功耗之間取得平衡。
    系統記憶體總容量為 16GB，可支援高強度多工處理與大型遊戲執行。
    儲存部分則配置一顆 1TB 容量的 NVMe 規格固態硬碟，
    相較於傳統 SATA SSD 具備更快的資料傳輸效率與更低的延遲表現。"""))

    for chunk in llm.stream(messages):
        print(chunk.content, end="", flush=True)
        
    # Load environment variables from .env file
    

if __name__ == "__main__":
    main()
