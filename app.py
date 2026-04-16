import streamlit as st
import plotly.graph_objects as go
import numpy as np

def main():
    st.set_page_config(page_title="Betelgeuse Size Comparison", layout="wide")
    st.title("☀️ 베텔게우스 vs 태양계 실제 크기 비교")
    st.write("마우스 휠을 사용하여 확대/축소해 보세요. 중심에 있는 태양이 얼마나 작은지 확인할 수 있습니다.")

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
    colors = ['#A9A9A9', '#E3CF57', '#1E90FF', '#FF4500', '#DEB887']
    orbits = ["수성 궤도", "금성 궤도", "지구 궤도", "화성 궤도", "목성 궤도"]
    
    for i, orbit in enumerate(orbits):
        r_orbit = data[orbit]
        fig.add_trace(go.Scatter(
            x=r_orbit * np.cos(theta),
            y=r_orbit * np.sin(theta),
            mode='lines',
            line=dict(color=colors[i], width=1.5, dash='dash'),
            name=f"{orbit} (약 {r_orbit} R⊙)"
        ))

    # 3. 태양 그리기 (중심에 작은 점)
    fig.add_trace(go.Scatter(
        x=[0], y=[0],
        mode='markers',
        marker=dict(size=6, color='yellow', line=dict(width=1, color='white')),
        name="태양 (1 R⊙)"
    ))

    # 레이아웃 설정 (에러 수정됨)
    fig.update_layout(
        width=800,
        height=800,
        paper_bgcolor="black", # 전체 배경
        plot_bgcolor="black",  # 차트 배경
        showlegend=True,
        xaxis=dict(showgrid=False, zeroline=False, visible=False, range=[-1200, 1200]),
        yaxis=dict(showgrid=False, zeroline=False, visible=False, range=[-1200, 1200]),
        legend=dict(font=dict(color="white"), bgcolor="rgba(0,0,0,0)"),
        margin=dict(l=0, r=0, t=50, b=0)
    )

    st.plotly_chart(fig, use_container_width=True)

    st.info("""
    **🔭 관측 포인트:**
    1. **마우스 휠**로 중심을 계속 확대해 보세요.
    2. 화성 궤도(빨간 점선)까지 베텔게우스 안에 쏙 들어와 있는 것을 볼 수 있습니다.
    3. 태양은 정말 작아서 아주 많이 확대해야 보입니다!
    """)

if __name__ == "__main__":
    main()
