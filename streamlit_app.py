import streamlit as st
from pathlib import Path

# ----- PAGE CONFIG -----
st.set_page_config(
    page_title="Gardens by the Bay Interactive",
    layout="wide",
    page_icon="🌿"
)

# ----- IMAGE PATHS -----
IMAGE_DIR = Path("image")
golden_garden = IMAGE_DIR / "image1.png"
cloud_flower_dome = IMAGE_DIR / "image2.png"
super_grove = IMAGE_DIR / "image3.png"

# ----- PAGE STYLE -----
st.markdown("""
    <style>
    body {
      background: linear-gradient(to right, #e8f5e9, #f1f8e9);
      font-family: "Poppins", sans-serif;
    }

    .gallery {
      display: flex;
      justify-content: center;
      gap: 30px;
      flex-wrap: wrap;
      margin-top: 40px;
    }

    .image-box {
      position: relative;
      width: 350px;
      height: 250px;
      overflow: hidden;
      border-radius: 20px;
      box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
      cursor: pointer;
      transition: transform 0.4s ease;
    }

    .image-box img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      transition: transform 0.4s ease;
    }

    .image-box:hover img {
      transform: scale(1.1);
    }

    .overlay {
      position: absolute;
      inset: 0;
      background: rgba(0, 0, 0, 0.5);
      color: white;
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
      opacity: 0;
      transition: opacity 0.4s ease;
      text-align: center;
      padding: 20px;
    }

    .image-box:hover .overlay {
      opacity: 1;
    }

    .overlay h2 {
      margin-bottom: 10px;
      font-size: 1.4em;
    }

    .overlay p {
      font-size: 0.95em;
    }
    </style>
""", unsafe_allow_html=True)

# ----- ROUTING LOGIC -----
query_params = st.query_params
page = query_params.get("page", ["home"])[0]

# ----- HOME PAGE -----
if page == "home":
    st.markdown("<h1 style='text-align:center;'>🌸 Gardens by the Bay Interactive Gallery</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;'>Hover to learn more, click to explore each attraction.</p>", unsafe_allow_html=True)

    html_gallery = f"""
    <div class="gallery">
      <a href="/?page=goldengarden">
        <div class="image-box">
          <img src="{golden_garden.as_posix()}" />
          <div class="overlay">
            <h2>Golden Garden</h2>
            <p>Spot the famous Bull Sculptures and enjoy lush landscaping at the entrance.</p>
          </div>
        </div>
      </a>

      <a href="/?page=flowerdome">
        <div class="image-box">
          <img src="{golden_garden.as_posix()}" />
          <div class="overlay">
            <h2>Flower Dome</h2>
            <p>Discover exotic blooms and seasonal floral artistry under glass.</p>
          </div>
        </div>
      </a>

      <a href="/?page=cloudforest">
        <div class="image-box">
          <img src="{cloud_flower_dome.as_posix()}" />
          <div class="overlay">
            <h2>Cloud Forest</h2>
            <p>Step into misty mountains and marvel at the world’s tallest indoor waterfall.</p>
          </div>
        </div>
      </a>
    </div>
    """
    st.markdown(html_gallery, unsafe_allow_html=True)
    st.markdown("<br><hr><p style='text-align:center; font-size:0.9em;'>© 2025 Gardens by the Bay Virtual Tour | Built with Streamlit</p>", unsafe_allow_html=True)

# ----- GOLDEN GARDEN PAGE -----
elif page == "goldengarden":
    st.image(golden_garden, use_container_width=True)
    st.header("Golden Garden 🐂")
    st.write("""
    The Golden Garden marks the entrance to the Gardens by the Bay, home to iconic **bull sculptures**  
    symbolizing prosperity and strength. Surrounded by lush greenery, it offers a beautiful prelude to the attractions beyond.
    """)
    st.page_link("app.py", label="← Back to Gallery", icon="🏠")

# ----- FLOWER DOME PAGE -----
elif page == "flowerdome":
    st.image(cloud_flower_dome, use_container_width=True)
    st.header("Flower Dome 🌼")
    st.write("""
    The Flower Dome is the world’s largest glass greenhouse, showcasing plants from Mediterranean and semi-arid regions.  
    Each season brings themed floral displays and art installations.
    """)
    st.page_link("app.py", label="← Back to Gallery", icon="🏠")

# ----- CLOUD FOREST PAGE -----
elif page == "cloudforest":
    st.image(super_grove, use_container_width=True)
    st.header("Cloud Forest ☁️")
    st.write("""
    Step into a mist-shrouded world of lush greenery and a spectacular indoor waterfall.  
    The Cloud Forest captures the cool-moist conditions found in tropical mountain regions.
    """)
    st.page_link("app.py", label="← Back to Gallery", icon="🏠")
