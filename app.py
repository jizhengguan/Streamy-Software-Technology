import streamlit as st
from streamy_core import TVShow, Season, Episode, Genre, Actor

# 设置页面配置
st.set_page_config(page_title="Streamy Backend Demo", page_icon="🎬", layout="wide")

st.title("🎬 Streamy Video Streaming Backend")
st.markdown("This is an interactive UI layer built with Streamlit to demonstrate the runtime logic of the `streamy_core.py` architecture.")

# 使用 Streamlit 的 Session State 来保持数据在刷新时不会丢失
if 'show_entry' not in st.session_state:
    # 初始化系统数据
    actor_one = Actor("Ashley Peacock")
    actor_two = Actor("Eddy Gerbil")
    sci_fi = Genre("Sci-Fi")
    
    show_entry = TVShow("Stranger Things", 2016, "Netflix")
    season_one = Season(1)
    episode_one = Episode("Chapter One: The Vanishing of Will Byers", 2880)
    
    season_one.add_episode(episode_one)
    show_entry.add_season(season_one)
    show_entry.link_actor(actor_one)
    show_entry.link_actor(actor_two)
    sci_fi.register_title(show_entry)
    
    st.session_state.show_entry = show_entry
    st.session_state.sci_fi = sci_fi

show_entry = st.session_state.show_entry
sci_fi = st.session_state.sci_fi

# 划分页面布局
col1, col2 = st.columns([1, 1])

with col1:
    st.header("📺 Media Details")
    st.write(f"**Title:** {show_entry.name}")
    st.write(f"**Release Year:** {show_entry.release_year}")
    st.write(f"**Network:** {show_entry.network}")
    st.write(f"**Seasons:** {len(show_entry.seasons)}")
    st.write(f"**Cast Actors:** {', '.join([a.full_name for a in show_entry.cast_actors])}")
    st.write(f"**Genres:** {sci_fi.genre_name}")

with col2:
    st.header("🔐 Playback Authentication")
    st.markdown("Simulate the dynamic authorization loop from our Sequence Diagram.")
    
    token_input = st.text_input("Enter Access Token:", value="VALID_STREAM_TOKEN_2026")
    
    if st.button("▶️ Play Media", type="primary"):
        st.subheader("Terminal Output:")
        # 捕获 print 的输出并显示在网页上
        import io
        import contextlib
        
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            is_success = show_entry.play_media(token_input)
            
        st.code(output.getvalue(), language="text")
        
        if is_success:
            st.success("✅ Playback Authorized (200 OK)")
        else:
            st.error("❌ Playback Unauthorized (401)")

st.divider()

st.header("🗑️ Structural Constraint Verification")
st.markdown("Test the cascading deletion logic (Composition vs Aggregation).")

if st.button("Purge TV Show Data", type="primary"):
    st.subheader("Terminal Output:")
    
    import io
    import contextlib
    output = io.StringIO()
    
    with contextlib.redirect_stdout(output):
        show_entry.purge_tv_show_data()
        
    st.code(output.getvalue(), language="text")
    
    # 更新 session state
    st.session_state.show_entry = show_entry
    st.info("Data purged. Note that Seasons and Reviews are cleared, but Actors remain intact!")