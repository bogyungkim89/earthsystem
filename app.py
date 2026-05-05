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
    st.header("🪨 지권의 층상 구조")
    st.markdown("지구 내부는 깊이에 따른 **구성 물질**과 **밀도** 변화, 그리고 지진파의 속도 변화를 기준으로 지각, 맨틀, 외핵, 내핵으로 구분됩니다.")
    
    col1, col2 = st.columns([1, 1])
    
    # 지권 데이터
    geo_data = pd.DataFrame({
        "구분": ["지각 (Crust)", "맨틀 (Mantle)", "외핵 (Outer Core)", "내핵 (Inner Core)"],
        "깊이 (km)": ["0 ~ 35", "35 ~ 2900", "2900 ~ 5150", "5150 ~ 6371"],
        "상태": ["고체", "고체 (유동성)", "액체", "고체"],
        "주요 구성 물질": ["규산염 암석 (O, Si, Al 등)", "감람암질 암석 (O, Si, Mg 등)", "철(Fe), 니켈(Ni)", "철(Fe), 니켈(Ni)"],
        "평균 밀도 (g/cm³)": [2.8, 4.5, 11.0, 13.0],
        "부피 비율 (%)": [1, 83, 15, 1]
    })
    
    with col1:
        st.dataframe(geo_data, hide_index=True, use_container_width=True)
        st.info("💡 **핵심 포인트:** 중심으로 갈수록 무거운 원소(철, 니켈)로 구성되어 있어 **밀도가 증가**합니다. 특히 외핵은 액체 상태로, 지구 자기장 형성의 원인이 됩니다.")
        
    with col2:
        # 도넛 차트로 부피 비율 시각화
        fig_geo = px.pie(geo_data, values='부피 비율 (%)', names='구분', hole=0.4,
                         title="지권의 부피 비율",
                         color_discrete_sequence=px.colors.sequential.YlOrBr)
        fig_geo.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_geo, use_container_width=True)

# ==========================================
# 2. 대기권 (Atmosphere) 탭
# ==========================================
with tab_atmo:
    st.header("☁️ 대기권의 온도 분포")
    st.markdown("대기권은 높이에 따른 **온도 변화**를 기준으로 대류권, 성층권, 중간권, 열권으로 구분됩니다.")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("조건 설정")
        st.markdown("체크박스를 선택하여 온도 분포가 어떻게 변하는지 단계별로 확인해보세요.")
        show_earth_rad = st.checkbox("지구 복사 에너지 방출", value=True)
        show_solar_rad = st.checkbox("태양 복사 에너지 흡수 (상층부)", value=False)
        show_ozone = st.checkbox("오존층 생성 (자외선 흡수)", value=False)
        
        st.markdown("---")
        st.markdown("""
        **층별 특징 요약**
        *   **대류권 (0~11km):** 기상 현상 발생, 위로 갈수록 기온 하강
        *   **성층권 (11~50km):** 오존층 존재(자외선 흡수), 안정한 층
        *   **중간권 (50~80km):** 최저 기온 형성, 유성 관측, 기상 현상 없음
        *   **열권 (80km~):** 오로라 발생, 낮과 밤의 기온차 큼
        """)
        
    with col2:
        # 고도 데이터 생성 (0 ~ 120km)
        altitude = np.linspace(0, 120, 200)
        temp = np.full_like(altitude, -273.15) # 절대 영도
        
        # 1단계: 지구 복사 에너지 (위로 갈수록 단순히 추워짐)
        if show_earth_rad:
            temp = 15 - 1.2 * altitude 
            
        # 2단계: 태양 복사 에너지 추가 (열권 가열)
        if show_earth_rad and show_solar_rad:
            # 80km 이상에서 태양 복사 에너지로 인해 가열됨
            temp = np.where(altitude > 80, (15 - 1.2 * 80) + (altitude - 80) * 3, temp)
            
        # 3단계: 오존층 추가 (성층권 가열) - 최종 W자 형태 완성
        if show_earth_rad and show_solar_rad and show_ozone:
            # 대류권 (0~11km): 15도에서 -50도까지 하강
            t_tropo = 15 - (65 / 11) * altitude
            # 성층권 (11~50km): -50도에서 0도까지 상승
            t_strato = -50 + (50 / 39) * (altitude - 11)
            # 중간권 (50~80km): 0도에서 -90도까지 하강
            t_meso = 0 - (90 / 30) * (altitude - 50)
            # 열권 (80km~): -90도에서 급격히 상승
            t_thermo = -90 + (150 / 40) * (altitude - 80)
            
            temp = np.piecewise(altitude, 
                                [altitude <= 11, (altitude > 11) & (altitude <= 50), (altitude > 50) & (altitude <= 80), altitude > 80],
                                [lambda x: 15 - (65 / 11) * x, 
                                 lambda x: -50 + (50 / 39) * (x - 11), 
                                 lambda x: 0 - (90 / 30) * (x - 50), 
                                 lambda x: -90 + (150 / 40) * (x - 80)])

        fig_atmo = go.Figure()
        
        if show_earth_rad:
            fig_atmo.add_trace(go.Scatter(x=temp, y=altitude, mode='lines', name='온도 분포', line=dict(color='red', width=3)))
            
            # 기준선 추가 (오존층이 켜졌을 때만 층 구분선 표시)
            if show_ozone and show_solar_rad:
                layers = [11, 50, 80]
                names = ["대류권계면", "성층권계면", "중간권계면"]
                for l, n in zip(layers, names):
                    fig_atmo.add_hline(y=l, line_dash="dash", line_color="gray", annotation_text=n)
                    
        fig_atmo.update_layout(
            title="고도에 따른 대기 온도 변화",
            xaxis_title="온도 (°C)",
            yaxis_title="고도 (km)",
            xaxis_range=[-100, 50],
            yaxis_range=[0, 120],
            height=600,
            hovermode="y unified"
        )
        st.plotly_chart(fig_atmo, use_container_width=True)

# ==========================================
# 3. 수권 (Hydrosphere) 탭
# ==========================================
with tab_hydro:
    st.header("🌊 수권의 층상 구조")
    st.markdown("해수는 깊이에 따른 **수온 변화**를 기준으로 혼합층, 수온약층, 심해층으로 구분됩니다.")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("환경 조건 조절")
        st.markdown("슬라이더를 조절하여 태양 복사 에너지와 바람이 수온 분포에 미치는 영향을 확인하세요.")
        
        # 슬라이더: 태양 복사 에너지 (표층 수온 결정)
        solar_energy = st.slider("☀️ 태양 복사 에너지 (표층 수온 °C)", min_value=5, max_value=30, value=20, step=1)
        
        # 슬라이더: 바람의 세기 (혼합층 두께 결정)
        wind_speed = st.slider("💨 바람의 세기 (m/s)", min_value=0, max_value=20, value=5, step=1)
        
        st.markdown("---")
        st.markdown("""
        **층별 특징 요약**
        *   **혼합층:** 바람에 의해 해수가 섞여 수온이 일정한 층. **바람이 강할수록 두꺼워짐.**
        *   **수온약층:** 깊어질수록 수온이 급격히 낮아지는 안정한 층. 물질과 에너지 교환 차단.
        *   **심해층:** 태양 에너지가 도달하지 않아 위도나 계절에 관계없이 수온이 낮고 일정함.
        """)
        
    with col2:
        # 수심 데이터 생성 (0 ~ 2000m)
        depth = np.linspace(0, 2000, 500)
        temp_hydro = np.zeros_like(depth)
        
        # 변수 설정
        surface_temp = solar_energy
        deep_temp = 4  # 심해층 온도는 약 4도로 일정
        mixed_layer_depth = wind_speed * 10  # 바람 1m/s당 10m 섞인다고 가정
        
        # 수온 계산 로직
        for i, d in enumerate(depth):
            if d <= mixed_layer_depth:
                # 혼합층: 표층 수온 유지
                temp_hydro[i] = surface_temp
            else:
                # 수온약층 및 심해층: 깊어질수록 지수 함수 형태로 심해층 온도에 수렴
                temp_hydro[i] = deep_temp + (surface_temp - deep_temp) * np.exp(-(d - mixed_layer_depth) / 200)

        fig_hydro = go.Figure()
        fig_hydro.add_trace(go.Scatter(x=temp_hydro, y=depth, mode='lines', name='수온 분포', line=dict(color='blue', width=3)))
        
        # 혼합층 경계선 표시
        if mixed_layer_depth > 0:
            fig_hydro.add_hline(y=mixed_layer_depth, line_dash="dash", line_color="orange", 
                                annotation_text=f"혼합층 하한선 ({mixed_layer_depth}m)", annotation_position="bottom right")

        fig_hydro.update_layout(
            title="깊이에 따른 해수 온도 변화",
            xaxis_title="수온 (°C)",
            yaxis_title="깊이 (m)",
            xaxis_range=[0, 35],
            yaxis_range=[2000, 0], # 수심이므로 y축을 뒤집음
            height=600,
            hovermode="y unified"
        )
        st.plotly_chart(fig_hydro, use_container_width=True)
