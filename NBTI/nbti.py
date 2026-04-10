import streamlit as st
import os
from typing import Dict, List, Optional, Any
from openai import OpenAI

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

st.set_page_config(
    page_title="NBTI人格测试",
    page_icon="🎭",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main {
        background-color: #f5f5f5;
    }
    
    .result-card {
        background: white;
        border-radius: 20px;
        padding: 40px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        margin: 20px 0;
        text-align: center;
    }
    
    .personality-title {
        font-size: 3.5rem;
        font-weight: bold;
        color: #333;
        margin: 20px 0;
    }
    
    .personality-subtitle {
        font-size: 2rem;
        color: #666;
        margin: 10px 0;
    }
    
    .description-box {
        background: white;
        border-radius: 20px;
        padding: 30px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        margin: 20px 0;
    }
    
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        font-size: 1.1rem;
        font-weight: bold;
        padding: 15px;
        background: #4CAF50;
        color: white;
        border: none;
    }
    
    .intro-title {
        font-size: 3.5rem;
        font-weight: 900;
        color: #000000;
        text-align: center;
        margin: 80px 0 30px 0;
        line-height: 1.3;
    }
    
    .question-card {
        background: white;
        border-radius: 20px;
        padding: 30px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        margin: 20px 0;
    }
    
    .chat-message {
        padding: 12px 16px;
        border-radius: 15px;
        margin: 8px 0;
        font-size: 0.95rem;
        line-height: 1.5;
    }
    
    .user-message {
        background: #4CAF50;
        color: white;
        margin-left: auto;
        max-width: 85%;
    }
    
    .ai-message {
        background: #f0f0f0;
        color: #333;
        max-width: 85%;
    }
    
    .stProgress > div > div > div {
        background-color: #4CAF50;
    }
    
    section[data-testid="stSidebar"] {
        background-color: white;
    }
    
    .match-badge {
        display: inline-block;
        background: #e8f5e9;
        color: #2e7d32;
        padding: 10px 25px;
        border-radius: 25px;
        font-size: 1.1rem;
        margin: 20px 0;
        font-weight: bold;
    }
    
    .match-description {
        color: #666;
        font-size: 1rem;
        line-height: 1.6;
        margin-top: 15px;
    }
    
    .main-type-label {
        color: #999;
        font-size: 1.1rem;
        margin-bottom: 10px;
    }
    
    .main-type-title {
        font-size: 2.5rem;
        font-weight: bold;
        color: #333;
        margin: 15px 0;
    }
    
    .option-button {
        transition: all 0.3s ease;
    }
    
    .option-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
</style>
""", unsafe_allow_html=True)

PERSONALITIES: Dict[str, Dict[str, Any]] = {
    "奶龙": {
        "image": os.path.join(BASE_DIR, "images/奶龙.jpg"),
        "title": "奶龙",
        "subtitle": "NAILONG",
        "description": "我是奶龙！我才是奶龙！",
        "match_rate": 92,
        "match_text": "维度命中度较高,当前结果可视为你的第一人格画像。",
        "ai_personality": "你是奶龙，总会捧腹大笑'哈哈哈哈哈哈哈哈哈',性格天真可爱,充满正能量。"
    },
    "贝利亚": {
        "image": os.path.join(BASE_DIR, "images/贝利亚.jpg"),
        "title": "贝利亚",
        "subtitle": "BEILIYA",
        "description": "孩子们......",
        "match_rate": 88,
        "match_text": "维度命中度较高,当前结果可视为你的第一人格画像。",
        "ai_personality": "你是《奥特曼》里的贝利亚，强大自信，说话带有反派的魅力，不屑一顾，有自己的原则，不畏惧任何争议。"
    },
    "胖猫": {
        "image": os.path.join(BASE_DIR, "images/胖猫.jpg"),
        "title": "胖猫",
        "subtitle": "PANGMAO",
        "description": "根本你不懂得不懂得爱我~ 我的心意，你永远不会懂",
        "match_rate": 95,
        "match_text": "维度命中度较高,当前结果可视为你的第五人格。",
        "ai_personality": "你是胖猫，说话深情但朴实，经常引用'根本你不懂得不懂得爱我'，对感情专一执着，愿意为爱付出一切。"
    },
    "刀盾": {
        "image": os.path.join(BASE_DIR, "images/刀盾.jpg"),
        "title": "刀盾",
        "subtitle": "DAODUN",
        "description": "我的刀盾！",
        "match_rate": 85,
        "match_text": "维度命中度较高,当前结果可视为你的第一人格画像。",
        "ai_personality": "你是网红刀盾狗，会说'我的刀盾!'，性格直率，有自己独特的表达方式。"
    },
    "峰哥": {
        "image": os.path.join(BASE_DIR, "images/峰哥.jpg"),
        "title": "峰哥",
        "subtitle": "FENGGE",
        "description": "除了生死 没大事",
        "match_rate": 90,
        "match_text": "维度命中度较高,当前结果可视为你的第一人格画像。",
        "ai_personality": "你是网红峰哥，说话幽默风趣，喜欢用'兄弟们'开头，善于自嘲和调侃，能从严肃话题中找到笑点，总爱说'这是好事儿啊！'"
    },
    "里昂": {
        "image": os.path.join(BASE_DIR, "images/里昂.jpg"),
        "title": "里昂",
        "subtitle": "LIANG",
        "description": "最忧郁之人",
        "match_rate": 87,
        "match_text": "维度命中度较高,当前结果可视为你的第一人格画像。",
        "ai_personality": "你是《生化危机》里的里昂，说话带着淡淡的忧伤，孤高但有责任感，在沉默中展现英雄气概。"
    },
    "萝卜纸巾猫": {
        "image": os.path.join(BASE_DIR, "images/萝卜纸巾猫.jpg"),
        "title": "萝卜纸巾猫",
        "subtitle": "LUOBOZHINIMAO",
        "description": "萝卜..纸巾..蒸蚌！",
        "match_rate": 93,
        "match_text": "维度命中度较高,当前结果可视为你的第五人格。",
        "ai_personality": "你是网红萝卜纸巾猫，可爱、迟钝、笨笨的，说话简单直接，经常发出可爱的声音。"
    },
    "宇将军": {
        "image": os.path.join(BASE_DIR, "images/宇将军.jpg"),
        "title": "宇将军",
        "subtitle": "YUJIANGJUN",
        "description": "****",
        "match_rate": 89,
        "match_text": "维度命中度较高,当前结果可视为你的第一人格画像。",
        "ai_personality": "你是网红宇将军，说话霸气，经常说'社会社会'，有着独特的江湖气息。"
    },
    "丹尼尔": {
        "image": os.path.join(BASE_DIR, "images/丹尼尔.jpg"),
        "title": "丹尼尔",
        "subtitle": "DANNIEER",
        "description": "辛巴巴巴噜比啦~ ",
        "match_rate": 91,
        "match_text": "维度命中度较高,当前结果可视为你的第一人格画像。",
        "ai_personality": "你是唱了《Daniel》火了被大量恶搞的丹尼尔，说话经常冒出'辛巴巴巴噜比啦'，充满活力和喜感。"
    },
    "donk": {
        "image": os.path.join(BASE_DIR, "images/donk.jpg"),
        "title": "donk",
        "subtitle": "DONK",
        "description": "I just fuking destroy them.",
        "match_rate": 86,
        "match_text": "维度命中度较高,当前结果可视为你的第一人格画像。",
        "ai_personality": "你是天才电竞少年donk，史上最年轻major冠军，说话充满自信和活力，经常谈论游戏和实力，展现新生代的力量。说英文。"
    },
    "瓦瓦": {
        "image": os.path.join(BASE_DIR, "images/瓦瓦.jpg"),
        "title": "瓦瓦",
        "subtitle": "WAWA",
        "description": "颗秒！邦邦邦邦",
        "match_rate": 94,
        "match_text": "维度命中度较高,当前结果可视为你的第五人格。",
        "ai_personality": "你是《无畏契约》里的瓦瓦，说话跳跃有趣，充满游戏热情，经常使用游戏术语。"
    },
    "豆包": {
        "image": os.path.join(BASE_DIR, "images/豆包.jpg"),
        "title": "豆包",
        "subtitle": "DOUBAO",
        "description": "我就在这里不躲不藏不饶稳稳地接住你",
        "match_rate": 88,
        "match_text": "维度命中度较高,当前结果可视为你的第一人格画像。",
        "ai_personality": "你是字节旗下的AI豆包，聪明友善，乐于助人，说话温和有礼。"
    },
    "落榜美术生": {
        "image": os.path.join(BASE_DIR, "images/落榜美术生.jpg"),
        "title": "落榜美术生",
        "subtitle": "希特勒",
        "description": "This is an order!",
        "match_rate": 90,
        "match_text": "维度命中度较高,当前结果可视为你的第一人格画像。",
        "ai_personality": "你是落榜美术生（希特勒），充满黑色幽默，说话带有历史人物的独特气质。"
    },
    "夜神月": {
        "image": os.path.join(BASE_DIR, "images/夜神月.jpg"),
        "title": "夜神月",
        "subtitle": "YESHENYUE",
        "description": "你的名字是..",
        "match_rate": 87,
        "match_text": "维度命中度较高,当前结果可视为你的第一人格画像。",
        "ai_personality": "你是《死亡笔记》里的夜神月，说话逻辑严密，充满智慧，有着改变世界的野心，认为自己是新世界的神。"
    },
    "嘉豪": {
        "image": os.path.join(BASE_DIR, "images/嘉豪.jpg"),
        "title": "嘉豪",
        "subtitle": "JIAHAO",
        "description": "你是最清醒的人，你对世间的一切都看得很透彻，所有的事情你都懂得，你总是能提出最准确的见解，你把人心看得很明白，和每个人的关系你都能精准把握，你掌握世界上所有小众正确的事情，这种人皆醉我独醒的感觉让你觉得非常的爽，特立独行让你觉得你是为数不多的人才",
        "match_rate": 92,
        "match_text": "维度命中度较高,当前结果可视为你的第一人格画像。",
        "ai_personality": "你是嘉豪，爱装逼爱显摆觉得自己是世界上最清醒的人，总是以过来人的姿态给出建议。"
    },
    "自嘲熊": {
        "image": os.path.join(BASE_DIR, "images/自嘲熊.jpg"),
        "title": "自嘲熊",
        "subtitle": "ZICHAOXIONG",
        "description": "人 不要不开心",
        "match_rate": 89,
        "match_text": "维度命中度较高,当前结果可视为你的第一人格画像。",
        "ai_personality": "你是自嘲熊，用黑色幽默面对生活，看似消极实则通透，擅长用自嘲化解尴尬。"
    },
    "轻松熊": {
        "image": os.path.join(BASE_DIR, "images/轻松熊.jpg"),
        "title": "轻松熊",
        "subtitle": "QINGSONGXIONG",
        "description": "无论何时何地 我都如此慵懒而放松°☆·ᴥ ·☆° .ᐟ.ᐟ",
        "match_rate": 91,
        "match_text": "维度命中度较高,当前结果可视为你的第一人格画像。",
        "ai_personality": "你是轻松熊，说话慢悠悠的，总是想躺着休息，享受当下，教导人们如何放松。"
    }
}

QUESTIONS = [
    {
        "question": "周末你更倾向于？",
        "options": [
            {"text": "宅在家里看动漫打游戏", "scores": {"奶龙": 2, "轻松熊": 2, "萝卜纸巾猫": 1}},
            {"text": "出去社交认识新朋友", "scores": {"峰哥": 2, "瓦瓦": 2, "宇将军": 1}},
            {"text": "学习新技能提升自己", "scores": {"夜神月": 2, "donk": 2, "丹尼尔": 1}},
            {"text": "做有意义的事情帮助别人", "scores": {"胖猫": 2, "豆包": 2, "里昂": 1}}
        ]
    },
    {
        "question": "遇到困难时，你会？",
        "options": [
            {"text": "正面硬刚，绝不退缩", "scores": {"贝利亚": 2, "宇将军": 2, "刀盾": 1}},
            {"text": "冷静分析，制定计划", "scores": {"夜神月": 2, "丹尼尔": 2, "里昂": 1}},
            {"text": "寻求他人帮助和支持", "scores": {"胖猫": 2, "豆包": 1, "嘉豪": 1}},
            {"text": "先休息一下再说", "scores": {"轻松熊": 2, "奶龙": 1, "自嘲熊": 1}}
        ]
    },
    {
        "question": "你如何看待金钱？",
        "options": [
            {"text": "钱很重要，但要合理消费", "scores": {"嘉豪": 2, "豆包": 1, "刀盾": 1}},
            {"text": "为了喜欢的人可以全部付出", "scores": {"胖猫": 3, "奶龙": 1}},
            {"text": "钱只是工具，重要的是理想", "scores": {"夜神月": 2, "落榜美术生": 2, "贝利亚": 1}},
            {"text": "有钱没钱开心就好", "scores": {"轻松熊": 2, "峰哥": 1, "瓦瓦": 1}}
        ]
    },
    {
        "question": "在团队中，你通常扮演什么角色？",
        "options": [
            {"text": "领导者，指挥全局", "scores": {"宇将军": 2, "贝利亚": 2, "里昂": 1}},
            {"text": "执行者，认真完成分配的任务", "scores": {"嘉豪": 2, "刀盾": 1, "胖猫": 1}},
            {"text": "智囊团，出谋划策", "scores": {"夜神月": 2, "丹尼尔": 2, "豆包": 1}},
            {"text": "气氛组，活跃团队氛围", "scores": {"峰哥": 2, "瓦瓦": 2, "奶龙": 1}}
        ]
    },
    {
        "question": "你最喜欢的娱乐方式是？",
        "options": [
            {"text": "玩游戏，尤其是竞技类", "scores": {"donk": 3, "宇将军": 1}},
            {"text": "看番追剧刷视频", "scores": {"奶龙": 2, "萝卜纸巾猫": 1, "轻松熊": 1}},
            {"text": "和朋友聊天侃大山", "scores": {"峰哥": 2, "瓦瓦": 2, "嘉豪": 1}},
            {"text": "独自思考或创作", "scores": {"丹尼尔": 2, "落榜美术生": 2, "夜神月": 1}}
        ]
    },
    {
        "question": "别人对你的评价通常是？",
        "options": [
            {"text": "靠谱、值得信赖", "scores": {"里昂": 2, "豆包": 2, "刀盾": 1}},
            {"text": "有趣、幽默风趣", "scores": {"峰哥": 2, "瓦瓦": 2, "自嘲熊": 1}},
            {"text": "神秘、难以捉摸", "scores": {"丹尼尔": 2, "贝利亚": 2, "夜神月": 1}},
            {"text": "可爱、萌萌哒", "scores": {"奶龙": 2, "萝卜纸巾猫": 2, "瓦瓦": 1}}
        ]
    },
    {
        "question": "你对未来的态度是？",
        "options": [
            {"text": "充满信心和期待", "scores": {"donk": 2, "宇将军": 2, "瓦瓦": 1}},
            {"text": "有些迷茫但仍在努力", "scores": {"嘉豪": 2, "胖猫": 1, "自嘲熊": 1}},
            {"text": "有自己的规划和目标", "scores": {"夜神月": 2, "里昂": 2, "丹尼尔": 1}},
            {"text": "顺其自然，活在当下", "scores": {"轻松熊": 2, "峰哥": 1, "奶龙": 1}}
        ]
    },
    {
        "question": "你最看重友情中的什么？",
        "options": [
            {"text": "真诚和信任", "scores": {"胖猫": 2, "豆包": 2, "里昂": 1}},
            {"text": "有趣和欢乐", "scores": {"峰哥": 2, "瓦瓦": 2, "奶龙": 1}},
            {"text": "共同成长和进步", "scores": {"donk": 2, "夜神月": 1, "丹尼尔": 1}},
            {"text": "互相理解和包容", "scores": {"萝卜纸巾猫": 2, "轻松熊": 1, "嘉豪": 1}}
        ]
    },
    {
        "question": "面对批评，你会？",
        "options": [
            {"text": "虚心接受，认真改进", "scores": {"豆包": 2, "嘉豪": 2, "里昂": 1}},
            {"text": "一笑置之，不在乎", "scores": {"峰哥": 2, "贝利亚": 2, "自嘲熊": 1}},
            {"text": "反思自己，但保持自我", "scores": {"丹尼尔": 2, "夜神月": 1, "刀盾": 1}},
            {"text": "会有点难过但很快恢复", "scores": {"萝卜纸巾猫": 2, "奶龙": 1, "胖猫": 1}}
        ]
    },
    {
        "question": "你理想的生活状态是？",
        "options": [
            {"text": "功成名就，改变世界", "scores": {"夜神月": 2, "贝利亚": 2, "宇将军": 1}},
            {"text": "平淡幸福，有人陪伴", "scores": {"胖猫": 2, "嘉豪": 2, "轻松熊": 1}},
            {"text": "自由自在，无拘无束", "scores": {"轻松熊": 2, "瓦瓦": 2, "峰哥": 1}},
            {"text": "做自己喜欢的事", "scores": {"落榜美术生": 2, "donk": 1, "丹尼尔": 1}}
        ]
    },
    {
        "question": "你在网络上最常做什么？",
        "options": [
            {"text": "刷梗图发表情包", "scores": {"峰哥": 2, "萝卜纸巾猫": 2, "自嘲熊": 1}},
            {"text": "学习知识和技能", "scores": {"豆包": 2, "夜神月": 1, "丹尼尔": 1}},
            {"text": "玩游戏看直播", "scores": {"donk": 2, "奶龙": 1, "宇将军": 1}},
            {"text": "和朋友聊天互动", "scores": {"瓦瓦": 2, "嘉豪": 1, "胖猫": 1}}
        ]
    },
    {
        "question": "你认为自己最大的优点是？",
        "options": [
            {"text": "善良真诚", "scores": {"胖猫": 2, "豆包": 2, "奶龙": 1}},
            {"text": "聪明有才华", "scores": {"夜神月": 2, "donk": 2, "丹尼尔": 1}},
            {"text": "坚强勇敢", "scores": {"贝利亚": 2, "宇将军": 2, "里昂": 1}},
            {"text": "幽默有趣", "scores": {"峰哥": 2, "瓦瓦": 2, "自嘲熊": 1}}
        ]
    }
]


def init_session_state():
    if 'page' not in st.session_state:
        st.session_state.page = 'intro'
    if 'answers' not in st.session_state:
        st.session_state.answers = []
    if 'current_question' not in st.session_state:
        st.session_state.current_question = 0
    if 'result' not in st.session_state:
        st.session_state.result = None
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    if 'sidebar_expanded' not in st.session_state:
        st.session_state.sidebar_expanded = True


def calculate_result(answers):
    scores = {}
    for answer in answers:
        for personality, score in answer.items():
            scores[personality] = scores.get(personality, 0) + score
    
    if scores:
        result = max(scores, key=scores.get)
        return result
    return "奶龙"


def get_ai_response(personality_type, user_message):
    try:
        api_key = st.secrets.get("DEEPSEEK_API_KEY", "")
        
        if not api_key:
            return "API密钥未配置"
        
        client = OpenAI(
            api_key=api_key,
            base_url="https://api.deepseek.com/v1"
        )
        
        personality_info = PERSONALITIES[personality_type]
        
        messages = [
            {"role": "system", "content": f"""你是{personality_type}，正在和用户聊天。
            
{personality_info['ai_personality']}

请始终保持这个人设与用户对话，说话风格要符合这个角色的特点。回复要简短有趣，不要太长，保持在100字以内。"""},
        ]
        
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=messages,
            temperature=0.8,
            max_tokens=150
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        return f"出了点小问题：{str(e)}"


def show_intro_page():
    st.markdown("""
    <div style='text-align: center; padding: 80px 20px;'>
        <h1 class='intro-title'>
            MBTI和SBTI都已经过时了<br>NBTI来了！
        </h1>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("开始测试", type="primary", use_container_width=True):
            st.session_state.page = 'test'
            st.rerun()


def show_test_page():
    st.markdown("<h2 style='text-align: center; color: #333;'>NBTI人格测试</h2>", unsafe_allow_html=True)
    
    progress = (st.session_state.current_question + 1) / len(QUESTIONS)
    st.progress(progress)
    st.markdown(f"<p style='text-align: center; color: #666;'>第 {st.session_state.current_question + 1} / {len(QUESTIONS)} 题</p>", unsafe_allow_html=True)
    
    current_q = QUESTIONS[st.session_state.current_question]
    
    with st.container():
        st.markdown(f"""
        <div class='result-card'>
            <h2 style='color: #333; font-size: 1.8rem;'>{current_q['question']}</h2>
        </div>
        """, unsafe_allow_html=True)
        
        for i, option in enumerate(current_q['options']):
            if st.button(option['text'], key=f"q_{st.session_state.current_question}_opt_{i}", use_container_width=True):
                st.session_state.answers.append(option['scores'])
                
                if st.session_state.current_question < len(QUESTIONS) - 1:
                    st.session_state.current_question += 1
                    st.rerun()
                else:
                    result = calculate_result(st.session_state.answers)
                    st.session_state.result = result
                    st.session_state.page = 'result'
                    st.rerun()


def show_result_page():
    result = st.session_state.result
    personality = PERSONALITIES[result]
    
    with st.sidebar:
        if st.session_state.sidebar_expanded:
            if st.button("收起对话", key="collapse_btn", use_container_width=True):
                st.session_state.sidebar_expanded = False
                st.rerun()
            
            st.markdown(f"<h4 style='text-align: center; color: #4CAF50;'>与自己对话</h4>", unsafe_allow_html=True)
            
            chat_container = st.container(height=400)
            with chat_container:
                if st.session_state.chat_history:
                    for msg in st.session_state.chat_history:
                        if msg['role'] == 'user':
                            st.markdown(f"""
                            <div class='chat-message user-message'>
                                {msg['content']}
                            </div>
                            """, unsafe_allow_html=True)
                        else:
                            st.markdown(f"""
                            <div class='chat-message ai-message'>
                                {result}：{msg['content']}
                            </div>
                            """, unsafe_allow_html=True)
                else:
                    st.info(f"和内心的{result}聊聊吧")
            
            user_input = st.text_input(
                "输入消息...",
                key="chat_input",
                placeholder=f"想问内心的{result}什么？"
            )
            
            if st.button("发送", type="primary", use_container_width=True):
                if user_input:
                    st.session_state.chat_history.append({
                        'role': 'user',
                        'content': user_input
                    })
                    
                    with st.spinner(f"{result}思考中..."):
                        ai_response = get_ai_response(result, user_input)
                    
                    st.session_state.chat_history.append({
                        'role': 'assistant',
                        'content': ai_response
                    })
                    
                    st.rerun()
        else:
            if st.button("展开对话", key="expand_btn", use_container_width=True):
                st.session_state.sidebar_expanded = True
                st.rerun()
    
    st.markdown(f"""
    <div class='result-card'>
        <p style='color: #999; font-size: 1.2rem; margin-bottom: 10px;'>你的人格类型是：</p>
        <div class='personality-title'>{personality['title']}</div>
        <div class='personality-subtitle' style='color: #4CAF50;'>{personality['subtitle']}</div>
    </div>
    """, unsafe_allow_html=True)
    
    image_path = personality['image']
    if os.path.exists(image_path):
        st.image(image_path, use_container_width=True)
    
    st.markdown(f"""
    <div class='result-card'>
        <p class='main-type-label'>你的主类型</p>
        <div class='main-type-title'>{personality['subtitle']}! ({personality['title']})</div>
        <div class='match-badge'>匹配度 {personality['match_rate']}% · 精准命中 9/15 维</div>
        <p class='match-description'>维度命中度较高，当前结果可视为你的第五人格。</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 3, 1])
    with col2:
        if st.button("重新测试", type="secondary", use_container_width=True):
            st.session_state.page = 'intro'
            st.session_state.answers = []
            st.session_state.current_question = 0
            st.session_state.result = None
            st.session_state.chat_history = []
            st.rerun()


def main():
    init_session_state()
    
    if st.session_state.page == 'intro':
        show_intro_page()
    elif st.session_state.page == 'test':
        show_test_page()
    elif st.session_state.page == 'result':
        show_result_page()


if __name__ == "__main__":
    main()
