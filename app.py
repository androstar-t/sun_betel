import streamlit as st
import plotly.graph_objects as go
import numpy as np

def main():
    st.set_page_config(page_title="Betelgeuse Size Comparison", layout="wide")
    st.title("☀️ 베텔게우스 vs 태양계 실제 크기 비교")
    st.write("마우스 휠을 사용하여 확대/축소해 보세요. 태양이 얼마나 작은지 확인할 수 있습니다.")

    # 1 단위 = 태양의 반경 (1 R_sun)
    data = {
        "태양": 1,
        "수성 궤도": 83,
        "금성 궤도": 155,
        "지구 궤도": 215,
        "화성 궤도": 327,
        "베텔게우스 (평균)": 900,
        "목성 궤도": 1118,
        "토성 궤도": 2048
    }

    fig = go.Figure()

    # 1. 베텔게우스 그리기 (중심 0,0)
    theta = np.linspace(0, 2*np.pi, 200)
    r_bet = data["베텔게우스 (평균)"]
    fig.add_trace(go.Scatter(
        x=r_bet * np.cos(theta),
        y=r_bet * np.sin(theta),
        fill="toself",
        fillcolor='rgba(255, 69, 0, 0.3)',
        line=dict(color="orangered", width=2),
        name=f"베텔게우스 (약 {r_bet} R⊙)",
        hoverinfo='name'
    ))

    # 2. 행성 궤도들 그리기
    colors = ['#A9A9A9', '#E3CF57', '#1E90FF', '#FF4500', '#DEB887', '#F4A460']
    orbits = ["수성 궤도", "금성 궤도", "지구 궤도", "화성 궤도", "목성 궤도"]
    
    for i, orbit in enumerate(orbits):
        r_orbit = data[orbit]
        fig.add_trace(go.Scatter(
            x=r_orbit * np.cos(theta),
            y=r_orbit * np.sin(theta),
            mode='lines',
            line=dict(color=colors[i], width=1, dash='dash'),
            name=f"{orbit} (약 {r_orbit} R⊙)"
        ))

    # 3. 태양 그리기 (실제 비율 - 중심에 아주 작은 점)
    fig.add_trace(go.Scatter(
        x=[0], y=[0],
        mode='markers',
        marker=dict(size=4, color='yellow', line=dict(width=1, color='white')),
        name="태양 (1 R⊙ - 실제 비율)"
    ))

    # 레이아웃 설정
    fig.update_layout(
        width=900,
        height=900,
        backgroundcolor="black",
        paper_bgcolor="black",
        plot_bgcolor="black",
        showlegend=True,
        xaxis=dict(showgrid=False, zeroline=False, visible=False, range=[-1200, 1200]),
        yaxis=dict(showgrid=False, zeroline=False, visible=False, range=[-1200, 1200]),
        legend=dict(font=dict(color="white"), bgcolor="rgba(0,0,0,0)")
    )

    st.plotly_chart(fig, use_container_width=True)

    st.info("""
    **💡 관전 포인트:**
    * **베텔게우스의 거대함:** 베텔게우스는 화성 궤도를 완전히 집어삼키고 목성 궤도 근처까지 뻗어 있습니다.
    * **태양의 크기:** 처음 화면에서는 태양이 거의 보이지 않습니다. 중심부를 아주 크게 확대해야 노란 점(태양)이 드러납니다.
    * **중심 일치:** 모든 천체의 중심을 태양의 위치에 맞추어 비교했습니다.
    """)

if __name__ == "__main__":
    main()
