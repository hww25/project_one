import math
import streamlit as st

st.title("🧪 元素人格测试仪")

# 初始化 session_state 中的分数
if "fire_score" not in st.session_state:
    st.session_state.fire_score = 0
if "water_score" not in st.session_state:
    st.session_state.water_score = 0
if "thunder_score" not in st.session_state:
    st.session_state.thunder_score = 0
if "phase" not in st.session_state:
    st.session_state.phase = "main"  # main, tiebreak, result
if "tie_elements" not in st.session_state:
    st.session_state.tie_elements = []
if "final_score" not in st.session_state:
    st.session_state.final_score = [0, 0, 0]

name = st.text_input("输入你的代号：", "见习炼金术士")

# 问题1
choice1 = st.radio(
    "1. 团队项目中遇到难题，你会：",
    ["主动请缨，带领大家冲锋", "冷静分析，制定详细计划", "先收集信息，再做决定", "观察他人行动后再跟进"],
    key="q1"
)

# 问题2
choice2 = st.radio(
    "2. 收到不友好的批评时，你会：",
    ["立刻反驳，维护自己", "默默接受，事后反思", "询问细节，了解原因", "表面接受，内心抗拒"],
    key="q2"
)

# 问题3
choice3 = st.radio(
    "3. 周末空闲时，你更倾向于：",
    ["参加热闹的聚会或户外活动", "在家看书、看电影放松", "学习一项新技能", "和好朋友深度聊天"],
    key="q3"
)

# 问题4
choice4 = st.radio(
    "4. 面对突发状况，你的第一反应是：",
    ["迅速行动，解决问题", "保持镇定，观察形势", "分析利弊，权衡选择", "寻求他人帮助"],
    key="q4"
)

# 问题5
choice5 = st.radio(
    "5. 做决策时，你更依赖：",
    ["直觉和灵感", "逻辑和数据", "经验和先例", "他人的意见"],
    key="q5"
)

# 问题6
choice6 = st.radio(
    "6. 学习新事物时，你更喜欢：",
    ["边做边学，在实践中摸索", "先掌握理论，再动手", "观看教程视频学习", "找老师或前辈指导"],
    key="q6"
)

# 问题7
choice7 = st.radio(
    "7. 当工作压力很大时，你会：",
    ["化压力为动力，加倍努力", "调整心态，寻找放松方式", "分析压力来源，制定应对策略", "与同事倾诉，寻求支持"],
    key="q7"
)

# 问题8
choice8 = st.radio(
    "8. 在团队中，你更愿意扮演：",
    ["领导者，引领方向", "协调者，促进沟通", "分析者，提供方案", "支持者，保障执行"],
    key="q8"
)

# 问题9
choice9 = st.radio(
    "9. 面对新的挑战，你通常：",
    ["兴奋不已，跃跃欲试", "谨慎评估，稳步推进", "分析风险，制定计划", "寻求经验，借鉴他人"],
    key="q9"
)

# 问题10
choice10 = st.radio(
    "10. 你更喜欢怎样的生活节奏：",
    ["充实忙碌，充满激情", "平稳舒适，享受当下", "规律有序，追求效率", "灵活多变，随心而行"],
    key="q10"
)

# 元素信息
element_info = {
    "fire": {"name": "🔥 火元素", "index": 0},
    "water": {"name": "💧 水元素", "index": 1},
    "thunder": {"name": "🌩️ 雷元素", "index": 2}
}

# 额外问题库，根据不同的平局组合准备
tiebreak_questions = {
    ("fire", "water"): {
        "question": "🔥💧 火与水之间，你更倾向于：",
        "options": [
            {"text": "激情四射，活出自我", "element": "fire"},
            {"text": "温润如玉，润物无声", "element": "water"}
        ]
    },
    ("fire", "thunder"): {
        "question": "🔥🌩️ 火与雷之间，你更倾向于：",
        "options": [
            {"text": "热情奔放，引领潮流", "element": "fire"},
            {"text": "思维敏锐，洞察先机", "element": "thunder"}
        ]
    },
    ("water", "thunder"): {
        "question": "💧🌩️ 水与雷之间，你更倾向于：",
        "options": [
            {"text": "沉稳内敛，深思熟虑", "element": "water"},
            {"text": "快速反应，灵活应变", "element": "thunder"}
        ]
    },
    ("fire", "water", "thunder"): {
        "question": "🔥💧🌩️ 三者中，你最喜欢：",
        "options": [
            {"text": "烈焰般的热情与勇气", "element": "fire"},
            {"text": "流水般的智慧与包容", "element": "water"},
            {"text": "雷电般的力量与迅捷", "element": "thunder"}
        ]
    }
}

# 一次性提交并计算分数
if st.button("开始最终匹配") and st.session_state.phase == "main":
    # 根据当前选项更新 session_state 中的分数
    st.session_state.fire_score = 0
    st.session_state.water_score = 0
    st.session_state.thunder_score = 0

    # 问题1评分
    if choice1 == "主动请缨，带领大家冲锋":
        st.session_state.fire_score += 5
    elif choice1 == "冷静分析，制定详细计划":
        st.session_state.water_score += 5
    elif choice1 == "先收集信息，再做决定":
        st.session_state.thunder_score += 5
    else:
        st.session_state.water_score += 2
        st.session_state.thunder_score += 2

    # 问题2评分
    if choice2 == "立刻反驳，维护自己":
        st.session_state.fire_score += 5
    elif choice2 == "默默接受，事后反思":
        st.session_state.water_score += 5
    elif choice2 == "询问细节，了解原因":
        st.session_state.thunder_score += 5
    else:
        st.session_state.fire_score += 2
        st.session_state.water_score += 2

    # 问题3评分
    if choice3 == "参加热闹的聚会或户外活动":
        st.session_state.fire_score += 5
    elif choice3 == "在家看书、看电影放松":
        st.session_state.water_score += 5
    elif choice3 == "学习一项新技能":
        st.session_state.thunder_score += 5
    else:
        st.session_state.fire_score += 2
        st.session_state.thunder_score += 2

    # 问题4评分
    if choice4 == "迅速行动，解决问题":
        st.session_state.fire_score += 5
    elif choice4 == "保持镇定，观察形势":
        st.session_state.water_score += 5
    elif choice4 == "分析利弊，权衡选择":
        st.session_state.thunder_score += 5
    else:
        st.session_state.water_score += 2
        st.session_state.thunder_score += 2

    # 问题5评分
    if choice5 == "直觉和灵感":
        st.session_state.fire_score += 5
    elif choice5 == "逻辑和数据":
        st.session_state.water_score += 5
    elif choice5 == "经验和先例":
        st.session_state.thunder_score += 5
    else:
        st.session_state.fire_score += 2
        st.session_state.water_score += 2

    # 问题6评分
    if choice6 == "边做边学，在实践中摸索":
        st.session_state.fire_score += 5
    elif choice6 == "先掌握理论，再动手":
        st.session_state.water_score += 5
    elif choice6 == "观看教程视频学习":
        st.session_state.thunder_score += 5
    else:
        st.session_state.water_score += 2
        st.session_state.thunder_score += 2

    # 问题7评分
    if choice7 == "化压力为动力，加倍努力":
        st.session_state.fire_score += 5
    elif choice7 == "调整心态，寻找放松方式":
        st.session_state.water_score += 5
    elif choice7 == "分析压力来源，制定应对策略":
        st.session_state.thunder_score += 5
    else:
        st.session_state.fire_score += 2
        st.session_state.water_score += 2

    # 问题8评分
    if choice8 == "领导者，引领方向":
        st.session_state.fire_score += 5
    elif choice8 == "协调者，促进沟通":
        st.session_state.water_score += 5
    elif choice8 == "分析者，提供方案":
        st.session_state.thunder_score += 5
    else:
        st.session_state.water_score += 2
        st.session_state.thunder_score += 2

    # 问题9评分
    if choice9 == "兴奋不已，跃跃欲试":
        st.session_state.fire_score += 5
    elif choice9 == "谨慎评估，稳步推进":
        st.session_state.water_score += 5
    elif choice9 == "分析风险，制定计划":
        st.session_state.thunder_score += 5
    else:
        st.session_state.fire_score += 2
        st.session_state.thunder_score += 2

    # 问题10评分
    if choice10 == "充实忙碌，充满激情":
        st.session_state.fire_score += 5
    elif choice10 == "平稳舒适，享受当下":
        st.session_state.water_score += 5
    elif choice10 == "规律有序，追求效率":
        st.session_state.thunder_score += 5
    else:
        st.session_state.fire_score += 2
        st.session_state.water_score += 2

    # 获取当前分数
    scores = {
        "fire": st.session_state.fire_score,
        "water": st.session_state.water_score,
        "thunder": st.session_state.thunder_score
    }
    st.session_state.final_score = [
        st.session_state.fire_score,
        st.session_state.water_score,
        st.session_state.thunder_score
    ]

    # 找出最高分
    max_score = max(scores.values())
    # 找出所有得分等于最高分的元素
    tie_elements = [elem for elem, score in scores.items() if score == max_score]
    
    if len(tie_elements) > 1:
        st.session_state.tie_elements = tie_elements
        st.session_state.phase = "tiebreak"
        st.rerun()
    else:
        st.session_state.phase = "result"
        st.rerun()

# 平局决胜阶段
if st.session_state.phase == "tiebreak":
    st.markdown("---")
    st.subheader("⚖️ 决胜题")
    
    tie_elements = st.session_state.tie_elements
    tie_key = tuple(sorted(tie_elements))
    
    tie_q = tiebreak_questions.get(tie_key)
    if tie_q:
        tie_choice = st.radio(
            tie_q["question"],
            [opt["text"] for opt in tie_q["options"]],
            key="tie_q"
        )
        
        if st.button("确定最终选择"):
            selected_option = next(opt for opt in tie_q["options"] if opt["text"] == tie_choice)
            winner_element = selected_option["element"]
            
            # 在决胜元素中给胜者加5分
            for elem in tie_elements:
                idx = element_info[elem]["index"]
                if elem == winner_element:
                    st.session_state.final_score[idx] += 5
            
            st.session_state.phase = "result"
            st.rerun()

# 结果阶段
if st.session_state.phase == "result":
    # 获取最终分数
    user = st.session_state.final_score

    profiles = {
        "🔥 烈焰型": [42, 13, 13],
        "💧 潮汐型": [13, 42, 13],
        "🌩️ 雷电型": [13, 13, 42],
        "🌪️ 平衡游侠": [25, 25, 25]
    }

    # 评价内容
    evaluations = {
        "🔥 烈焰型": {
            "strengths": "你充满热情与活力，行动力强，勇于挑战。",
            "weaknesses": "有时可能过于冲动，需要学会倾听他人意见。",
            "suggestion": "在行动前多给自己一点思考的时间，平衡激情与理性。"
        },
        "💧 潮汐型": {
            "strengths": "你沉稳内敛，善于思考，富有耐心和同理心。",
            "weaknesses": "决策时可能过于谨慎，容易错失良机。",
            "suggestion": "相信自己的直觉，勇敢地迈出第一步。"
        },
        "🌩️ 雷电型": {
            "strengths": "你思维敏捷，善于分析，学习能力强。",
            "weaknesses": "有时会显得过于理性，缺乏人情味。",
            "suggestion": "多关注他人的情感需求，让理性与感性并存。"
        },
        "🌪️ 平衡游侠": {
            "strengths": "你兼具多种特质，适应能力强，善于协调各方。",
            "weaknesses": "可能在某些方面不够突出，容易随波逐流。",
            "suggestion": "找到自己真正热爱的领域，深耕细作。"
        }
    }

    # 添加分割线
    st.markdown("---")
    
    # 结果区域
    with st.container():
        st.subheader("🧪 测试结果")
        
        # 显示与各类型的距离
        st.markdown("### 匹配度分析")
        min_dist = float('inf')
        best_match = ""
        for title, coords in profiles.items():
            dist = math.sqrt(
                (user[0] - coords[0]) ** 2 +
                (user[1] - coords[1]) ** 2 +
                (user[2] - coords[2]) ** 2
            )
            if dist < 12:
                st.success(f"与 {title} 的距离: {dist:.2f} (高度匹配)")
            elif dist < 25:
                st.info(f"与 {title} 的距离: {dist:.2f} (中等匹配)")
            else:
                st.warning(f"与 {title} 的距离: {dist:.2f} (低匹配)")
            if dist < min_dist:
                min_dist = dist
                best_match = title

        # 显示最终结果
        st.markdown("### 最终结果")
        st.balloons()
        st.markdown(f"""
        <div style="background-color: #f0f8ff; padding: 20px; border-radius: 10px; text-align: center;">
            <h2 style="color: #333;">{name}，你最接近的模板是：</h2>
            <h1 style="color: #ff6b6b;">{best_match}</h1>
        </div>
        """, unsafe_allow_html=True)

        # 显示评价
        st.markdown("---")
        st.markdown("### 📋 人格评价")
        eval_data = evaluations[best_match]
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div style="background-color: #d4edda; padding: 15px; border-radius: 8px;">
                <h4 style="color: #155724;">🌟 优点</h4>
                <p style="color: #155724;">{eval_data['strengths']}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div style="background-color: #f8d7da; padding: 15px; border-radius: 8px;">
                <h4 style="color: #721c24;">⚡ 待改进</h4>
                <p style="color: #721c24;">{eval_data['weaknesses']}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div style="background-color: #d1ecf1; padding: 15px; border-radius: 8px;">
                <h4 style="color: #0c5460;">💡 建议</h4>
                <p style="color: #0c5460;">{eval_data['suggestion']}</p>
            </div>
            """, unsafe_allow_html=True)

        # 显示分数详情
        st.markdown("---")
        st.markdown("### 📊 得分详情")
        total = sum(user)
        st.progress(user[0] / 55, text=f"🔥 火元素: {user[0]}分 ({user[0]/total*100:.1f}%)")
        st.progress(user[1] / 55, text=f"💧 水元素: {user[1]}分 ({user[1]/total*100:.1f}%)")
        st.progress(user[2] / 55, text=f"🌩️ 雷元素: {user[2]}分 ({user[2]/total*100:.1f}%)")

    # 添加重置按钮
    if st.button("重新测试"):
        for key in st.session_state:
            del st.session_state[key]
        st.rerun()
