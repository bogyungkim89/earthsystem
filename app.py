import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px

# 페이지 설정
st.set_page_config(page_title="지구시스템 시뮬레이터", page_icon="🌍", layout="wide")

st.title("🌍 지구시스템 시뮬레이터")
st.markdown("지구시스템을 구성하는 **지권, 대기권, 수권**의 구조와 특징을 알아보는 인터랙티브 시뮬레이터입니다.")

# 탭 구성
tab_geo, tab_atmo, tab_hydro = st.tabs(["🪨 지권 (Geosphere)", "☁️ 대기권 (Atmosphere)", "🌊 수권 (Hydrosphere)"])

# ==========================================
# 1. 지권 (Geosphere) 탭
# ==========================================
with tab_geo:
    st.header("🪨 지권의 층상 구조 및 단면")
    st.markdown("지구 내부는 깊이에 따른 **구성 물질**과 **밀도** 변화를 기준으로 지각, 맨틀, 외핵, 내핵으로 구분됩니다. 중심으로 갈수록 밀도가 증가합니다.")
    
    col_desc, col_plot = st.columns([1, 1.5])
    
    # 지권 데이터
    geo_data = pd.DataFrame({
        "구분": ["지각 (Crust)", "맨틀 (Mantle)", "외핵 (Outer Core)", "내핵 (Inner Core)"],
        "실제 깊이 (km)": ["0 ~ 35", "35 ~ 2900", "2900 ~ 5150", "5150 ~ 6371"],
        "상태": ["고체", "고체 (유동성)", "액체", "고체"],
        "주요 구성 물질": ["규산염 암석", "감람암질 암석", "철(Fe), 니켈(Ni)", "철(Fe), 니켈(Ni)"],
        "평균 밀도 (g/cm³)": [2.8, 4.5, 11.0, 13.0],
        "부피 비율 (%)": [1, 83, 15, 1]
    })
    
    with col_desc:
        st.subheader("층별 특징 상세 정보")
        st.dataframe(geo_data, hide_index=True, use_container_width=True)
        st.info("💡 **핵심 포인트:** 지진파의 속도 변화를 통해 층상 구조를 발견했습니다. 외핵은 액체 상태로, 지구 자기장을 형성하는 데 중요한 역할을 합니다.")
        
        # 도넛 차트로 부피 비율 시각화
        fig_geo_pie = px.pie(geo_data, values='부피 비율 (%)', names='구분', hole=0.4,
                             title="지권의 부피 비율", color_discrete_sequence=px.colors.sequential.YlOrBr)
        fig_geo_pie.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_geo_pie, use_container_width=True)

    with col_plot:
        st.subheader("지구 내부 구형 단면도 (1/4 절단면)")
        st.caption("※ 시각적 편의를 위해 **지각의 두께를 과장**하여 표현했습니다. 실제 깊이는 마우스를 올려 확인하세요.")
        
        fig_cross = go.Figure()
        
        # 시각용 경계 (지각을 두껍게: 5800 ~ 6371로 설정)
        visual_boundaries = [0, 1221, 3471, 5800, 6371] 
        
        colors = ["#8B0000", "#A0522D", "#CD853F", "#DAA520"]
        names_ko = ["내핵", "외핵", "맨틀", "지각"]
        actual_depths = ["5150 ~ 6371", "2900 ~ 5150", "35 ~ 2900", "0 ~ 35"]
        states = ["고체", "액체", "고체 (유동성)", "고체"]
        materials = ["철(Fe), 니켈(Ni)", "철(Fe), 니켈(Ni)", "감람암질 암석", "규산염 암석"]

        # 0도 ~ 90도(pi/2) 부채꼴 그리기
        theta = np.linspace(0, np.pi/2, 100) 
        
        for i in range(4):
            r_inner = visual_boundaries[i]
            r_outer = visual_boundaries[i+1]
            
            x_outer = r_outer * np.cos(theta)
            y_outer = r_outer * np.sin(theta)
            
            x_inner = r_inner * np.cos(theta)[::-1]
            y_inner = r_inner * np.sin(theta)[::-1]
            
            x_wedge = np.concatenate([x_outer, x_inner, [x_outer[0]]])
            y_wedge = np.concatenate([y_outer, y_inner, [y_outer[0]]])
            
            # 마우스 호버 시 보여질 정확한 정보
            hover_text = f"<b>{names_ko[i]}</b><br>실제 깊이: {actual_depths[i]} km<br>상태: {states[i]}<br>주요 물질: {materials[i]}"
            
            fig_cross.add_trace(go.Scatter(
                x=x_wedge, y=y_wedge, fill='toself', fillcolor=colors[i], 
                line=dict(color='white', width=1), name=names_ko[i],
                hoverinfo='text', text=hover_text
            ))

            # 단면도 위에 텍스트 주석 고정 표시
            mid_r = (r_inner + r_outer) / 2
            if i == 3:  # 지각의 경우 텍스트 위치 살짝 조정
                mid_r = 6150 
                
            x_ann = mid_r * np.cos(np.pi / 4)
            y_ann = mid_r * np.sin(np.pi / 4)
            
            # 텍스트 색상 (밝은 배경인 지각만 검은색, 나머지는 흰색)
            text_color = "black" if i == 3 else "white"
            
            fig_cross.add_annotation(
                x=x_ann, y=y_ann,
                text=f"<b>{names_ko[i]}</b><br><span style='font-size:11px'>{states[i]}<br>{materials[i]}</span>",
                showarrow=False,
                font=dict(color=text_color, size=13),
                align="center"
            )

        fig_cross.update_layout(
            xaxis=dict(scaleanchor="y", scaleratio=1, showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            plot_bgcolor='white', height=550, margin=dict(l=0, r=0, t=30, b=0),
            showlegend=False
        )
        st.plotly_chart(fig_cross, use_container_width=True)

# ==========================================
# 2. 대기권 (Atmosphere) 탭
# ==========================================
with tab_atmo:
    st.header("☁️ 대기권의 온도 및 현상 분포")
    st.markdown("대기권은 높이에 따른 **온도 변화**를 기준으로 대류권, 성층권, 중간권, 열권으로 구분됩니다.")
    
    col_controls, col_plots = st.columns([1, 2])
    
    with col_controls:
        st.subheader("온도 변화 조건")
        # 모두 체크 해제된 상태로 시작 (value=False)
        show_earth_rad = st.checkbox("지구 복사 에너지 방출", value=False)
        show_solar_rad = st.checkbox("태양 복사 에너지 흡수 (열권 가열)", value=False)
        show_ozone = st.checkbox("오존층 생성 (성층권 자외선 흡수)", value=False)
        
        st.markdown("---")
        st.subheader("주요 현상 표시")
        # 모두 체크 해제된 상태로 시작 (value=False)
        show_weather = st.checkbox("⛈️ 기상 현상 (대류권)", value=False)
        show_ozone_layer_marker = st.checkbox("☀️ 오존층 위치 (성층권)", value=False)
        show_meteors = st.checkbox("🌠 유성 관측 (중간권)", value=False)
        show_auroras = st.checkbox("🌌 오로라 발생 (열권)", value=False)
        
    with col_plots:
        # 고도 데이터 생성 (0 ~ 120km)
        altitude = np.linspace(0, 120, 200)
        
        # 온도 계산 로직 (기본값은 절대영도로 설정되어 차트 범위 밖으로 숨김 처리됨)
        temp = np.full_like(altitude, -273.15) 
        if show_earth_rad and not show_solar_rad and not show_ozone:
            temp = 15 - 1.2 * altitude 
        elif show_earth_rad and show_solar_rad and not show_ozone:
            temp = np.piecewise(altitude, [altitude <= 80, altitude > 80],
                               [lambda x: 15 - 1.2 * x, lambda x: (15 - 1.2 * 80) + (x - 80) * 3])
        elif show_earth_rad and show_solar_rad and show_ozone:
            temp = np.piecewise(altitude, 
                                [altitude <= 11, (altitude > 11) & (altitude <= 50), (altitude > 50) & (altitude <= 80), altitude > 80],
                                [lambda x: 15 - (65 / 11) * x, 
                                 lambda x: -50 + (50 / 39) * (x - 11), 
                                 lambda x: 0 - (90 / 30) * (x - 50), 
                                 lambda x: -90 + (150 / 40) * (x - 80)])

        fig_atmo = go.Figure()
        
        # 온도가 계산되었을 때만 선형 차트를 그림
        if show_earth_rad:
            fig_atmo.add_trace(go.Scatter(x=temp, y=altitude, mode='lines', name='온도 분포', line=dict(color='red', width=3)))
        
        # 층 구분선 추가
        layers = [{"alt": 0, "name": "지표"}, {"alt": 11, "name": "대류권계면"}, {"alt": 50, "name": "성층권계면"}, {"alt": 80, "name": "중간권계면"}]
        for l in layers:
            fig_atmo.add_hline(y=l["alt"], line_dash="dash", line_color="darkgray")
            fig_atmo.add_annotation(x=-110, y=l["alt"] + 2, text=l["name"], showarrow=False)
            
        # 현상 표시 마커 추가
        if show_weather:
            fig_atmo.add_hrect(y0=0, y1=11, fillcolor="lightblue", opacity=0.3, line_width=0)
            fig_atmo.add_annotation(x=10, y=5.5, text="⛈️ 기상 현상", font=dict(color='blue'), showarrow=False)
        if show_ozone_layer_marker:
            fig_atmo.add_hrect(y0=20, y1=30, fillcolor="lightyellow", opacity=0.4, line_width=0)
            fig_atmo.add_annotation(x=10, y=25, text="☀️ 오존층", font=dict(color='darkgoldenrod'), showarrow=False)
        if show_meteors:
            fig_atmo.add_trace(go.Scatter(x=[0], y=[65], mode='markers+text', marker=dict(size=12, color='orange'), text=['🌠 유성 관측'], textposition='bottom center', name='유성'))
        if show_auroras:
            fig_atmo.add_trace(go.Scatter(x=[30], y=[100], mode='markers+text', marker=dict(size=15, color='green'), text=['🌌 오로라 발생'], textposition='bottom center', name='오로라'))
        
        fig_atmo.update_layout(
            title="고도에 따른 대기 온도 및 현상 분포",
            xaxis_title="온도 (°C)", yaxis_title="고도 (km)",
            xaxis_range=[-120, 50], yaxis_range=[0, 120],
            height=600, hovermode="y unified"
        )
        st.plotly_chart(fig_atmo, use_container_width=True)

# ==========================================
# 3. 수권 (Hydrosphere) 탭
# ==========================================
with tab_hydro:
    st.header("🌊 수권의 층상 구조")
    st.markdown("해수는 깊이에 따른 **수온 변화**를 기준으로 혼합층, 수온약층, 심해층으로 구분됩니다.")
    
    col_hydro_controls, col_hydro_plot = st.columns([1, 2])
    
    with col_hydro_controls:
        st.subheader("환경 조건 조절")
        # 최소값으로 시작 (value를 각 슬라이더의 min_value와 동일하게 설정)
        solar_energy = st.slider("☀️ 태양 복사 에너지 (표층 수온 °C)", min_value=5, max_value=35, value=5, step=1)
        wind_speed = st.slider("💨 바람의 세기 (m/s)", min_value=0, max_value=30, value=0, step=1)
        
    with col_hydro_plot:
        depth = np.linspace(0, 2000, 500)
        deep_temp = 4  
        mixed_layer_depth = wind_speed * 15 
        
        temp_hydro = np.zeros_like(depth)
        for i, d in enumerate(depth):
            if d <= mixed_layer_depth:
                temp_hydro[i] = solar_energy
            else:
                temp_hydro[i] = deep_temp + (solar_energy - deep_temp) * np.exp(-(d - mixed_layer_depth) / 250)

        fig_hydro = go.Figure()
        fig_hydro.add_trace(go.Scatter(x=temp_hydro, y=depth, mode='lines', name='해수 온도 분포', line=dict(color='blue', width=3)))
        
        if mixed_layer_depth > 0:
            fig_hydro.add_hline(y=mixed_layer_depth, line_dash="dash", line_color="orange")
            fig_hydro.add_annotation(x=solar_energy+2, y=mixed_layer_depth, text=f"혼합층 하한선", showarrow=False, font=dict(color="orange"))
            fig_hydro.add_annotation(x=solar_energy - (solar_energy-deep_temp)/3, y=mixed_layer_depth/2, text="혼합층", font=dict(size=14, color='orange'), showarrow=False)
            
        fig_hydro.add_hline(y=1000, line_dash="dot", line_color="darkgray")
        fig_hydro.add_annotation(x=solar_energy-1, y=(1000 + mixed_layer_depth)/2, text="수온약층", font=dict(size=14, color='blue'), showarrow=False)
        fig_hydro.add_annotation(x=solar_energy - (solar_energy-deep_temp)/1.5, y=1500, text="심해층", font=dict(size=14, color='darkblue'), showarrow=False)

        fig_hydro.update_layout(
            title="깊이에 따른 해수 온도 변화",
            xaxis_title="수온 (°C)", yaxis_title="깊이 (m)",
            xaxis_range=[0, 35], yaxis_range=[2000, 0], 
            height=600, hovermode="y unified"
        )
        st.plotly_chart(fig_hydro, use_container_width=True)
