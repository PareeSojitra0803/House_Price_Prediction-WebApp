import streamlit as st


def load_css():

    st.markdown("""
<style>

/* =====================================================
   GOOGLE FONT
===================================================== */

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

html,
body,
[class*="css"]{

    font-family:'Poppins',sans-serif;

}


/* =====================================================
   MAIN BACKGROUND
===================================================== */

[data-testid="stAppViewContainer"]{

    background:#F7F4EF;

}


/* =====================================================
   HEADER
===================================================== */

[data-testid="stHeader"]{

    background:transparent;

}


[data-testid="stToolbar"]{

    right:1.5rem;

}


/* =====================================================
   SIDEBAR
===================================================== */

[data-testid="stSidebar"]{

    background:#FFFFFF;

}


/* =====================================================
   GLOBAL TEXT
===================================================== */

html,
body,
div,
span,
label,
small,
p,
li{

    color:#555555 !important;

}


/* =====================================================
   HEADINGS
===================================================== */

h1{

    color:#4E3D31 !important;

    font-weight:700;

    letter-spacing:-0.5px;

}

h2{

    color:#5B4636 !important;

    font-weight:700;

}

h3{

    color:#5B4636 !important;

    font-weight:600;

}

h4,h5,h6{

    color:#6A5646 !important;

}


/* =====================================================
   PARAGRAPHS
===================================================== */

p{

    line-height:1.8;

    font-size:16px;

}


/* =====================================================
   LINKS
===================================================== */

a{

    color:#739D79 !important;

    text-decoration:none;

}

a:hover{

    color:#4F7A56 !important;

}


/* =====================================================
   HORIZONTAL LINE
===================================================== */

hr{

    border:1px solid #E8DFD4;

}


/* =====================================================
   METRIC CARDS
===================================================== */

div[data-testid="metric-container"]{

    background:#FFFFFF;

    border-radius:18px;

    border:1px solid #ECE7DF;

    padding:18px;

    box-shadow:0 10px 24px rgba(0,0,0,.05);

    transition:0.25s;

}


div[data-testid="metric-container"]:hover{

    transform:translateY(-3px);

    box-shadow:0 14px 28px rgba(0,0,0,.08);

}


/* =====================================================
   METRIC LABELS
===================================================== */

div[data-testid="metric-container"] label{

    color:#777777 !important;

}


div[data-testid="metric-container"] div{

    color:#3E3E3E !important;

}


/* =====================================================
   BUTTONS
===================================================== */

.stButton>button{

    width:100%;

    background:#8FB996;

    color:white !important;

    border:none;

    border-radius:12px;

    font-weight:600;

    padding:12px 18px;

    transition:.25s;

    box-shadow:0 6px 14px rgba(143,185,150,.25);

}


.stButton>button:hover{

    background:#739D79;

    transform:translateY(-2px);

    box-shadow:0 8px 18px rgba(115,157,121,.35);

}


/* =====================================================
   MARKDOWN
===================================================== */

.stMarkdown{

    color:#555555 !important;

}


/* =====================================================
   WIDGET LABELS
===================================================== */

[data-testid="stWidgetLabel"]{

    color:#555555 !important;

    font-weight:500;

}


/* =====================================================
   ALERTS
===================================================== */

.stAlert{

    border-radius:14px;

}


/* =====================================================
   EXPANDERS
===================================================== */

.streamlit-expanderHeader{

    color:#555555 !important;

    font-weight:600;

}


/* =====================================================
   DATAFRAME
===================================================== */

[data-testid="stDataFrame"]{

    border-radius:14px;

    overflow:hidden;

}


/* =====================================================
   FOOTER
===================================================== */

footer{

    visibility:hidden;

}


#MainMenu{

    visibility:hidden;

}


/* =====================================================
   INPUT BOXES
===================================================== */

.stNumberInput input,
.stTextInput input,
.stTextArea textarea{

    background:#FFFFFF !important;

    color:#444444 !important;

    border:1px solid #D8D4CB !important;

    border-radius:12px !important;

    box-shadow:none !important;

}


/* Number Input Buttons */

.stNumberInput button{

    background:#F5F1EB !important;

    color:#5B4636 !important;

    border:none !important;

}

.stNumberInput button:hover{

    background:#E6DDD0 !important;

}


/* =====================================================
   SELECT BOX
===================================================== */

.stSelectbox div[data-baseweb="select"]{

    background:#FFFFFF !important;

    border-radius:12px !important;

    border:1px solid #D8D4CB !important;

}

.stSelectbox div{

    color:#444444 !important;

}


/* =====================================================
   MULTISELECT
===================================================== */

.stMultiSelect div[data-baseweb="select"]{

    background:#FFFFFF !important;

    border-radius:12px !important;

}


/* =====================================================
   SLIDERS
===================================================== */

.stSlider{

    color:#4E3D31 !important;

}

/* Slider active track */

.stSlider [data-baseweb="slider"] div:nth-child(2){

    background:#8FB996 !important;

}

/* Slider thumb */

.stSlider [role="slider"]{

    background:#739D79 !important;

    border:3px solid white !important;

}


/* =====================================================
   CHECKBOX
===================================================== */

.stCheckbox{

    color:#4A4A4A !important;

}


/* =====================================================
   RADIO BUTTONS
===================================================== */

.stRadio{

    color:#4A4A4A !important;

}


/* =====================================================
   CODE BLOCKS
===================================================== */

pre{

    background:#FBF9F5 !important;

    border:1px solid #ECE7DF !important;

    border-radius:14px !important;

    color:#444444 !important;

}


/* =====================================================
   INLINE CODE
===================================================== */

code{

    color:#5B4636 !important;

}


/* =====================================================
   PANDAS TABLE
===================================================== */

table{

    border-radius:12px;

    overflow:hidden;

}


/* =====================================================
   IMAGE
===================================================== */

img{

    border-radius:18px;

}


/* =====================================================
   SUCCESS
===================================================== */

[data-testid="stSuccess"]{

    border-radius:14px;

}


/* =====================================================
   INFO
===================================================== */

[data-testid="stInfo"]{

    border-radius:14px;

}


/* =====================================================
   WARNING
===================================================== */

[data-testid="stWarning"]{

    border-radius:14px;

}


/* =====================================================
   ERROR
===================================================== */

[data-testid="stError"]{

    border-radius:14px;

}


/* =====================================================
   CARDS (Info / Success / Warning)
===================================================== */

[data-testid="stInfo"],
[data-testid="stSuccess"],
[data-testid="stWarning"],
[data-testid="stError"]{

    border:none !important;

    border-radius:18px !important;

    box-shadow:0 8px 18px rgba(0,0,0,.05);

    transition:.25s;

}

[data-testid="stInfo"]:hover,
[data-testid="stSuccess"]:hover,
[data-testid="stWarning"]:hover{

    transform:translateY(-3px);

}


/* =====================================================
   IMAGE STYLE
===================================================== */

img{

    border-radius:18px;

}


/* =====================================================
   SCROLLBAR
===================================================== */

::-webkit-scrollbar{

    width:10px;

}

::-webkit-scrollbar-track{

    background:#F3EEE8;

}

::-webkit-scrollbar-thumb{

    background:#A7C4A0;

    border-radius:10px;

}

::-webkit-scrollbar-thumb:hover{

    background:#739D79;

}


/* =====================================================
   REMOVE EXCESS TOP SPACE
===================================================== */

.block-container{

    padding-top:1rem !important;

    padding-bottom:2rem !important;

}


/* =====================================================
   HIDE STREAMLIT STATUS ELEMENTS
===================================================== */

[data-testid="stDecoration"]{

    display:none;

}

footer{

    visibility:hidden;

}

#MainMenu{

    visibility:hidden;

}


/* =====================================================
   SMOOTH ANIMATIONS
===================================================== */

*{

    transition:all .18s ease;

}


/* =====================================================
   MOBILE RESPONSIVE
===================================================== */

@media (max-width:768px){

    h1{

        font-size:32px !important;

    }

    h2{

        font-size:26px !important;

    }

    .block-container{

        padding-left:1rem !important;

        padding-right:1rem !important;

    }

}


</style>
""", unsafe_allow_html=True)