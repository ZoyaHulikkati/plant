"""
class_labels.py
---------------
All 38 PlantVillage dataset class names with rich metadata:
  - Display name
  - Plant name
  - Disease description
  - Recommended remedies
  - Severity level (Low / Medium / High)

Used by model_loader.py to enrich predictions with actionable information.
"""

# Ordered list of all 38 PlantVillage class names (folder names)
CLASS_NAMES = [
    "Apple___Apple_scab",
    "Apple___Black_rot",
    "Apple___Cedar_apple_rust",
    "Apple___healthy",
    "Blueberry___healthy",
    "Cherry_(including_sour)___Powdery_mildew",
    "Cherry_(including_sour)___healthy",
    "Corn_(maize)___Cercospora_leaf_spot_Gray_leaf_spot",
    "Corn_(maize)___Common_rust_",
    "Corn_(maize)___Northern_Leaf_Blight",
    "Corn_(maize)___healthy",
    "Grape___Black_rot",
    "Grape___Esca_(Black_Measles)",
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",
    "Grape___healthy",
    "Orange___Haunglongbing_(Citrus_greening)",
    "Peach___Bacterial_spot",
    "Peach___healthy",
    "Pepper,_bell___Bacterial_spot",
    "Pepper,_bell___healthy",
    "Potato___Early_blight",
    "Potato___Late_blight",
    "Potato___healthy",
    "Raspberry___healthy",
    "Soybean___healthy",
    "Squash___Powdery_mildew",
    "Strawberry___Leaf_scorch",
    "Strawberry___healthy",
    "Tomato___Bacterial_spot",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___Leaf_Mold",
    "Tomato___Septoria_leaf_spot",
    "Tomato___Spider_mites_Two-spotted_spider_mite",
    "Tomato___Target_Spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato___Tomato_mosaic_virus",
    "Tomato___healthy",
]

# Detailed metadata for each class
CLASS_INFO = {
    "Apple___Apple_scab": {
        "display_name": "Apple Scab",
        "plant": "Apple",
        "severity": "Medium",
        "description": (
            "Apple Scab is a fungal disease caused by Venturia inaequalis. "
            "It creates dark, velvety, or olive-brown spots on leaves, fruit, and young shoots. "
            "Infected leaves may curl and fall prematurely, weakening the tree over time."
        ),
        "remedies": [
            "Apply fungicides (captan, mancozeb) at bud break and repeat every 7–14 days.",
            "Rake and destroy fallen leaves to reduce fungal overwintering.",
            "Plant resistant apple varieties (e.g., Liberty, Enterprise).",
            "Prune canopy to improve airflow and reduce humidity.",
            "Avoid overhead irrigation; water at the base of the tree.",
        ],
    },
    "Apple___Black_rot": {
        "display_name": "Apple Black Rot",
        "plant": "Apple",
        "severity": "High",
        "description": (
            "Black Rot is caused by the fungus Botryosphaeria obtusa. "
            "It produces circular, brown lesions on leaves (frog-eye leaf spot) and causes fruit to "
            "shrivel into hard, black mummies. Bark cankers may also develop, girdling branches."
        ),
        "remedies": [
            "Prune and destroy infected wood, making cuts 15 cm below visible symptoms.",
            "Remove and dispose of mummified fruit from the tree and ground.",
            "Apply copper-based or thiophanate-methyl fungicides during the growing season.",
            "Improve canopy airflow through proper spacing and pruning.",
            "Avoid wounding trees during pruning (use sterilized tools).",
        ],
    },
    "Apple___Cedar_apple_rust": {
        "display_name": "Cedar Apple Rust",
        "plant": "Apple",
        "severity": "Medium",
        "description": (
            "Cedar Apple Rust is a fungal disease caused by Gymnosporangium juniperi-virginianae, "
            "requiring both apple/crabapple and Eastern red cedar as hosts. "
            "Bright orange, yellow spots appear on leaves, and tube-like structures form on the underside."
        ),
        "remedies": [
            "Remove nearby Eastern red cedar (Juniperus virginiana) trees if possible.",
            "Apply fungicides containing myclobutanil or mancozeb from pink bud stage.",
            "Plant resistant apple varieties (e.g., Redfree, Freedom).",
            "Spray preventatively during wet spring weather when spores are released.",
            "Destroy infected plant material and avoid composting it.",
        ],
    },
    "Apple___healthy": {
        "display_name": "Healthy Apple",
        "plant": "Apple",
        "severity": "None",
        "description": (
            "The apple plant appears healthy with no visible signs of disease or pest damage. "
            "Leaves are green, vigorous, and free from spots, lesions, or discolorations."
        ),
        "remedies": [
            "Continue regular watering and balanced fertilization.",
            "Monitor weekly for early signs of pests or disease.",
            "Apply preventative fungicide during wet seasons.",
            "Maintain proper pruning for airflow and light penetration.",
        ],
    },
    "Blueberry___healthy": {
        "display_name": "Healthy Blueberry",
        "plant": "Blueberry",
        "severity": "None",
        "description": (
            "The blueberry plant appears healthy with lush, vibrant leaves and no signs of infection. "
            "Blueberries thrive in acidic soil (pH 4.5–5.5) with good moisture retention."
        ),
        "remedies": [
            "Maintain soil pH between 4.5 and 5.5 for optimal health.",
            "Mulch heavily around the base to retain moisture.",
            "Net against birds during fruiting season.",
            "Water consistently, especially during fruit development.",
        ],
    },
    "Cherry_(including_sour)___Powdery_mildew": {
        "display_name": "Cherry Powdery Mildew",
        "plant": "Cherry",
        "severity": "Medium",
        "description": (
            "Powdery Mildew on cherries is caused by Podosphaera clandestina. "
            "White, powdery fungal growth appears on leaves and young shoots. "
            "Infected leaves curl, and severe infections can reduce fruit quality and yield."
        ),
        "remedies": [
            "Apply sulfur-based or potassium bicarbonate fungicides at first sign.",
            "Prune affected shoots and improve canopy airflow.",
            "Avoid excess nitrogen fertilization that promotes succulent growth.",
            "Use resistant cherry varieties where available.",
            "Spray neem oil as a natural preventative measure.",
        ],
    },
    "Cherry_(including_sour)___healthy": {
        "display_name": "Healthy Cherry",
        "plant": "Cherry",
        "severity": "None",
        "description": (
            "The cherry plant looks healthy with bright green leaves and no signs of disease. "
            "Cherries require well-drained soil, full sun, and consistent moisture for best results."
        ),
        "remedies": [
            "Prune after harvest to shape the tree and remove dead wood.",
            "Apply balanced fertilizer in early spring.",
            "Monitor for cherry fruit fly and apply traps if needed.",
            "Protect from late frosts with covers or sprinklers.",
        ],
    },
    "Corn_(maize)___Cercospora_leaf_spot_Gray_leaf_spot": {
        "display_name": "Corn Gray Leaf Spot",
        "plant": "Corn (Maize)",
        "severity": "High",
        "description": (
            "Gray Leaf Spot is caused by Cercospora zeae-maydis. "
            "It produces rectangular, tan-to-gray lesions with distinct parallel edges on leaves. "
            "In severe cases, entire leaves die, reducing photosynthesis and yield significantly."
        ),
        "remedies": [
            "Plant resistant corn hybrids.",
            "Rotate crops — avoid consecutive corn planting on the same field.",
            "Till crop residues to reduce overwintering inoculum.",
            "Apply strobilurin or triazole fungicides at VT/R1 growth stage.",
            "Ensure adequate plant spacing for good airflow.",
        ],
    },
    "Corn_(maize)___Common_rust_": {
        "display_name": "Corn Common Rust",
        "plant": "Corn (Maize)",
        "severity": "Medium",
        "description": (
            "Common Rust is caused by Puccinia sorghi. "
            "Small, circular-to-elongated, brick-red pustules appear on both leaf surfaces. "
            "Heavy infections can reduce grain fill and lower yields by up to 30%."
        ),
        "remedies": [
            "Plant rust-resistant corn hybrids.",
            "Apply triazole-based fungicides (e.g., propiconazole) at early infection.",
            "Monitor fields weekly during humid, cool conditions (60–77°F).",
            "Avoid late planting that coincides with rust spore release.",
            "Destroy infected debris after harvest.",
        ],
    },
    "Corn_(maize)___Northern_Leaf_Blight": {
        "display_name": "Corn Northern Leaf Blight",
        "plant": "Corn (Maize)",
        "severity": "High",
        "description": (
            "Northern Leaf Blight is caused by Setosphaeria turcica. "
            "Long, elliptical (cigar-shaped), gray-green to tan lesions form on lower leaves first. "
            "Severe outbreaks can cause 30–50% yield loss, especially if infection occurs before tasseling."
        ),
        "remedies": [
            "Plant resistant or tolerant hybrids (Ht1, Ht2, or Ht3 genes).",
            "Apply fungicides (propiconazole, azoxystrobin) at tasseling if lesions appear.",
            "Rotate with non-host crops like soybeans or wheat.",
            "Plow under crop debris to reduce spore load.",
            "Avoid dense planting to improve canopy drying.",
        ],
    },
    "Corn_(maize)___healthy": {
        "display_name": "Healthy Corn",
        "plant": "Corn (Maize)",
        "severity": "None",
        "description": (
            "The corn plant appears healthy with dark green, upright leaves and no visible lesions. "
            "Corn needs consistent moisture, nitrogen-rich soil, and full sun for optimal growth."
        ),
        "remedies": [
            "Side-dress with nitrogen fertilizer at V6 stage.",
            "Monitor for corn borer and rootworm; apply insecticide if threshold exceeded.",
            "Ensure 1 inch of water per week, especially during pollination.",
            "Scout fields weekly for early disease detection.",
        ],
    },
    "Grape___Black_rot": {
        "display_name": "Grape Black Rot",
        "plant": "Grape",
        "severity": "High",
        "description": (
            "Grape Black Rot is caused by Guignardia bidwellii. "
            "Circular, reddish-brown spots with dark borders appear on leaves. "
            "Infected berries shrivel into hard, black mummies. "
            "Without control, 80% of the crop can be lost in a wet season."
        ),
        "remedies": [
            "Apply mancozeb or myclobutanil fungicides beginning at bud break.",
            "Remove and destroy mummified berries and infected canes.",
            "Prune canopy aggressively to promote airflow and faster drying.",
            "Avoid overhead irrigation; use drip systems instead.",
            "Time fungicide applications with rainfall events during spring.",
        ],
    },
    "Grape___Esca_(Black_Measles)": {
        "display_name": "Grape Esca (Black Measles)",
        "plant": "Grape",
        "severity": "High",
        "description": (
            "Esca (Black Measles) is a complex fungal wood disease caused by Phaeomoniella chlamydospora "
            "and Phaeoacremonium species. Leaves show interveinal chlorosis and necrosis with a 'tiger stripe' pattern. "
            "Berries develop dark spots (measles). Vines may suddenly collapse and die."
        ),
        "remedies": [
            "There is no curative treatment; prevention through wound protection is key.",
            "Apply wound sealants (Greffe-Coat or Vitiseal) after pruning to prevent spore entry.",
            "Prune during dry weather to minimize infection risk.",
            "Remove and burn severely infected vines.",
            "Avoid large pruning wounds; use double pruning techniques.",
        ],
    },
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "display_name": "Grape Leaf Blight",
        "plant": "Grape",
        "severity": "Medium",
        "description": (
            "Grape Leaf Blight (Isariopsis Leaf Spot) is caused by Pseudocercospora vitis. "
            "Angular, dark brown spots with yellow halos appear on leaves. "
            "Severe infections cause premature defoliation, weakening the vine and reducing fruit quality."
        ),
        "remedies": [
            "Apply copper-based fungicides at first sign of symptoms.",
            "Ensure adequate airflow by proper trellising and shoot positioning.",
            "Remove and destroy heavily infected leaves.",
            "Maintain balanced nutrition — avoid excess nitrogen.",
            "Irrigate at the base and avoid wetting foliage.",
        ],
    },
    "Grape___healthy": {
        "display_name": "Healthy Grape",
        "plant": "Grape",
        "severity": "None",
        "description": (
            "The grapevine appears vigorous and healthy with green, fully expanded leaves and no signs of disease. "
            "Grapes thrive in well-drained soil with full sun and moderate humidity."
        ),
        "remedies": [
            "Maintain a preventative fungicide spray schedule during wet seasons.",
            "Train shoots for optimal sun exposure and airflow.",
            "Fertilize with potassium in mid-summer for fruit quality.",
            "Monitor for mealybugs and leafhoppers regularly.",
        ],
    },
    "Orange___Haunglongbing_(Citrus_greening)": {
        "display_name": "Citrus Greening (HLB)",
        "plant": "Orange (Citrus)",
        "severity": "High",
        "description": (
            "Huanglongbing (HLB), or Citrus Greening, is caused by the bacterium Candidatus Liberibacter asiaticus, "
            "spread by the Asian citrus psyllid insect. "
            "Leaves show asymmetric yellowing (blotchy mottle), and fruit becomes misshapen, bitter, and green at the base. "
            "This disease is INCURABLE and kills trees within 5–8 years. It is the most devastating citrus disease worldwide."
        ),
        "remedies": [
            "CRITICAL: There is no cure. Remove and destroy infected trees immediately to prevent spread.",
            "Control the Asian citrus psyllid vector with systemic insecticides (imidacloprid).",
            "Do not move plant material between infected and clean areas.",
            "Use certified disease-free nursery stock only.",
            "Research thermotherapy and antibiotic injections are experimental options.",
        ],
    },
    "Peach___Bacterial_spot": {
        "display_name": "Peach Bacterial Spot",
        "plant": "Peach",
        "severity": "High",
        "description": (
            "Bacterial Spot on peach is caused by Xanthomonas arboricola pv. pruni. "
            "Small, water-soaked spots appear on leaves, turning purple-brown with yellow halos. "
            "Infected leaves drop early (shot-hole appearance). Fruit develops sunken, scabby lesions reducing marketability."
        ),
        "remedies": [
            "Apply copper bactericides starting at shuck-split and through early summer.",
            "Plant resistant peach varieties (e.g., Contender, Redhaven).",
            "Avoid overhead sprinkler irrigation.",
            "Prune to open the canopy and reduce humidity.",
            "Avoid excessive nitrogen that promotes susceptible soft growth.",
        ],
    },
    "Peach___healthy": {
        "display_name": "Healthy Peach",
        "plant": "Peach",
        "severity": "None",
        "description": (
            "The peach tree appears healthy with lush green foliage and no visible signs of disease or pest activity. "
            "Peaches require well-drained soil, full sun, and regular irrigation for maximum fruit production."
        ),
        "remedies": [
            "Apply dormant oil spray in late winter before bud break.",
            "Thin fruit to 15–20 cm apart for better size and quality.",
            "Water deeply but infrequently, especially in summer.",
            "Scout for peach twig borers and oriental fruit moths.",
        ],
    },
    "Pepper,_bell___Bacterial_spot": {
        "display_name": "Bell Pepper Bacterial Spot",
        "plant": "Bell Pepper",
        "severity": "High",
        "description": (
            "Bacterial Spot of pepper is caused by Xanthomonas euvesicatoria. "
            "Leaves show small, water-soaked spots that enlarge and turn brown with yellow halos. "
            "Heavily infected leaves drop, exposing fruit to sunscald. Fruit lesions reduce marketability significantly."
        ),
        "remedies": [
            "Use certified disease-free seed and transplants.",
            "Apply copper-based bactericides weekly during warm, wet conditions.",
            "Practice a 2–3 year crop rotation with non-solanaceous plants.",
            "Remove and destroy infected plant debris after harvest.",
            "Avoid working in fields when plants are wet to reduce spread.",
        ],
    },
    "Pepper,_bell___healthy": {
        "display_name": "Healthy Bell Pepper",
        "plant": "Bell Pepper",
        "severity": "None",
        "description": (
            "The bell pepper plant appears healthy with dark green, glossy leaves and no signs of disease. "
            "Bell peppers need warm temperatures, well-drained fertile soil, and consistent watering."
        ),
        "remedies": [
            "Side-dress with calcium nitrate to prevent blossom-end rot.",
            "Mulch to retain moisture and regulate soil temperature.",
            "Stake plants to support heavy fruit loads.",
            "Monitor for aphids and spider mites; apply insecticidal soap if needed.",
        ],
    },
    "Potato___Early_blight": {
        "display_name": "Potato Early Blight",
        "plant": "Potato",
        "severity": "Medium",
        "description": (
            "Early Blight is caused by Alternaria solani. "
            "Concentric, ring-shaped, dark brown lesions (bulls-eye pattern) appear on older leaves first. "
            "Defoliation reduces tuber size and yield. Warm, wet conditions favor rapid spread."
        ),
        "remedies": [
            "Apply chlorothalonil or mancozeb fungicides every 7–10 days.",
            "Hilling potatoes helps prevent spore splash from soil to leaves.",
            "Use certified disease-free seed potatoes.",
            "Rotate potatoes with non-solanaceous crops (corn, grain).",
            "Destroy volunteer potato plants that can harbor disease.",
        ],
    },
    "Potato___Late_blight": {
        "display_name": "Potato Late Blight",
        "plant": "Potato",
        "severity": "High",
        "description": (
            "Late Blight is caused by Phytophthora infestans — the same pathogen responsible for the Irish Potato Famine. "
            "Dark, water-soaked lesions appear rapidly on leaves and stems with white mold on the underside in humid conditions. "
            "It can destroy an entire crop within days if conditions are favorable."
        ),
        "remedies": [
            "URGENT: Apply fungicides (mancozeb, cymoxanil, metalaxyl) immediately at first sign.",
            "Remove and destroy infected plant material away from the field.",
            "Use resistant potato varieties (e.g., Sarpo Mira, Defender).",
            "Monitor using late blight forecast models (e.g., BLITECAST).",
            "Haulm destruction (desiccation) before harvest protects tubers from infection.",
        ],
    },
    "Potato___healthy": {
        "display_name": "Healthy Potato",
        "plant": "Potato",
        "severity": "None",
        "description": (
            "The potato plant appears healthy with dark green compound leaves and no signs of blight or disease. "
            "Potatoes need loose, fertile, slightly acidic soil and consistent irrigation for best tuber production."
        ),
        "remedies": [
            "Hill plants 2–3 weeks after emergence and again before canopy closure.",
            "Keep soil consistently moist during tuber initiation stage.",
            "Scout weekly for Colorado potato beetle; apply insecticide if populations exceed threshold.",
            "Apply preventative fungicide spray during cool, wet periods.",
        ],
    },
    "Raspberry___healthy": {
        "display_name": "Healthy Raspberry",
        "plant": "Raspberry",
        "severity": "None",
        "description": (
            "The raspberry plant is healthy with bright green, compound leaves showing no signs of disease. "
            "Raspberries prefer well-drained, slightly acidic soil and require regular cane management."
        ),
        "remedies": [
            "Prune out floricanes after harvest and thin primocanes to 4–5 per foot.",
            "Trellis canes for support and better air circulation.",
            "Mulch with wood chips to suppress weeds and retain moisture.",
            "Apply a balanced fertilizer in early spring and after harvest.",
        ],
    },
    "Soybean___healthy": {
        "display_name": "Healthy Soybean",
        "plant": "Soybean",
        "severity": "None",
        "description": (
            "The soybean plant appears healthy with trifoliate, dark-green leaves and vigorous growth. "
            "Soybeans are nitrogen-fixing legumes that prefer warm temperatures and well-drained soils."
        ),
        "remedies": [
            "Inoculate seeds with Bradyrhizobium japonicum for optimal nitrogen fixation.",
            "Scout regularly for soybean aphids, spider mites, and bean leaf beetles.",
            "Apply potassium and phosphorus fertilizer based on soil test results.",
            "Practice crop rotation to manage soil-borne pathogens.",
        ],
    },
    "Squash___Powdery_mildew": {
        "display_name": "Squash Powdery Mildew",
        "plant": "Squash",
        "severity": "Medium",
        "description": (
            "Powdery Mildew on squash is caused by Podosphaera xanthii and Erysiphe cichoracearum. "
            "White, powdery fungal colonies cover leaf surfaces, reducing photosynthesis. "
            "Infected leaves turn yellow and die. Unlike most fungi, it thrives in dry conditions with high humidity."
        ),
        "remedies": [
            "Apply potassium bicarbonate, neem oil, or sulfur fungicide at first sign.",
            "Plant resistant squash varieties (e.g., Dunja, Astia).",
            "Spray leaves with dilute milk solution (40% milk, 60% water) as a natural remedy.",
            "Improve air circulation by spacing plants adequately.",
            "Remove and dispose of heavily infected leaves.",
        ],
    },
    "Strawberry___Leaf_scorch": {
        "display_name": "Strawberry Leaf Scorch",
        "plant": "Strawberry",
        "severity": "Medium",
        "description": (
            "Strawberry Leaf Scorch is caused by the fungus Diplocarpon earlianum. "
            "Small, irregular, dark purple spots appear on the upper leaf surface. "
            "As spots enlarge, the leaf surface appears scorched or burned. "
            "Heavy infection causes significant defoliation and reduced fruiting."
        ),
        "remedies": [
            "Apply myclobutanil or captan fungicides beginning in early spring.",
            "Remove old leaves after renovation (mowing) to reduce inoculum.",
            "Plant resistant strawberry varieties.",
            "Avoid overhead irrigation; use drip systems.",
            "Renovate beds after harvest by mowing, tilling between rows, and fertilizing.",
        ],
    },
    "Strawberry___healthy": {
        "display_name": "Healthy Strawberry",
        "plant": "Strawberry",
        "severity": "None",
        "description": (
            "The strawberry plant appears healthy with bright green, trifoliate leaves and no signs of disease. "
            "Strawberries thrive in slightly acidic, well-drained soil with full sun exposure."
        ),
        "remedies": [
            "Renovate beds after fruiting season by mowing leaves and thinning plants.",
            "Mulch with straw in winter to protect crowns from freezing.",
            "Apply balanced fertilizer after renovation for the next season.",
            "Scout for spider mites and tarnished plant bugs regularly.",
        ],
    },
    "Tomato___Bacterial_spot": {
        "display_name": "Tomato Bacterial Spot",
        "plant": "Tomato",
        "severity": "High",
        "description": (
            "Bacterial Spot is caused by Xanthomonas species. "
            "Water-soaked, circular spots appear on leaves and turn dark brown with yellow halos. "
            "Fruit develops slightly raised, scabby lesions. The disease spreads rapidly in warm, wet weather "
            "and can cause severe defoliation, exposing fruit to sunscald."
        ),
        "remedies": [
            "Apply copper bactericides combined with mancozeb on a weekly schedule.",
            "Use certified disease-free seed; treat seed with hot water (50°C for 25 minutes).",
            "Rotate tomatoes with non-solanaceous crops for at least 2 years.",
            "Avoid overhead irrigation and working in wet fields.",
            "Remove and destroy heavily infected plant debris promptly.",
        ],
    },
    "Tomato___Early_blight": {
        "display_name": "Tomato Early Blight",
        "plant": "Tomato",
        "severity": "Medium",
        "description": (
            "Early Blight is caused by Alternaria solani. "
            "Dark, concentric rings creating a bulls-eye pattern appear on older leaves first. "
            "Yellow halos surround lesions. Severely infected leaves turn yellow and drop, "
            "exposing fruit to sun damage and reducing yield."
        ),
        "remedies": [
            "Apply chlorothalonil, mancozeb, or copper fungicides every 7–10 days.",
            "Stake or cage plants to keep foliage off the soil.",
            "Mulch heavily around plants to prevent soil splash.",
            "Water at the base; avoid wetting foliage.",
            "Remove lower infected leaves promptly.",
        ],
    },
    "Tomato___Late_blight": {
        "display_name": "Tomato Late Blight",
        "plant": "Tomato",
        "severity": "High",
        "description": (
            "Late Blight is caused by Phytophthora infestans. "
            "Large, dark, water-soaked lesions rapidly expand on leaves and stems. "
            "White, fuzzy sporulation appears on leaf undersides during humid conditions. "
            "This is one of the most destructive tomato diseases — an entire planting can be lost within a week."
        ),
        "remedies": [
            "URGENT: Apply metalaxyl or cymoxanil fungicide immediately at first detection.",
            "Remove and bag all infected plant material — do not compost.",
            "Apply preventative fungicide sprays during cool, wet weather.",
            "Plant resistant varieties (e.g., Mountain Magic, Defiant PhR).",
            "Destroy volunteer tomato/potato plants that harbor the pathogen.",
        ],
    },
    "Tomato___Leaf_Mold": {
        "display_name": "Tomato Leaf Mold",
        "plant": "Tomato",
        "severity": "Medium",
        "description": (
            "Tomato Leaf Mold is caused by Passalora fulva (formerly Cladosporium fulvum). "
            "Pale green-to-yellow spots appear on the upper leaf surface, while olive-green to brown "
            "velvety mold grows on the underside. Primarily a greenhouse problem, it thrives in high humidity (>85%)."
        ),
        "remedies": [
            "Reduce greenhouse humidity below 85% through ventilation and heating.",
            "Apply fungicides (chlorothalonil, copper) at first sign.",
            "Space plants adequately and prune lower leaves for airflow.",
            "Use resistant tomato varieties with Cf genes.",
            "Avoid wetting foliage during irrigation.",
        ],
    },
    "Tomato___Septoria_leaf_spot": {
        "display_name": "Tomato Septoria Leaf Spot",
        "plant": "Tomato",
        "severity": "Medium",
        "description": (
            "Septoria Leaf Spot is caused by Septoria lycopersici. "
            "Numerous small, circular spots with dark brown margins and gray-white centers appear on lower leaves first. "
            "Tiny black specks (pycnidia) are visible in the center of spots. "
            "Defoliation progresses upward, reducing fruit yield and exposing it to sunscald."
        ),
        "remedies": [
            "Apply chlorothalonil or copper fungicides every 7–10 days from first symptom.",
            "Remove infected leaves immediately and dispose of them away from the garden.",
            "Stake plants and mulch to minimize soil splash.",
            "Rotate tomatoes with non-solanaceous crops for 2–3 years.",
            "Avoid working in the garden when foliage is wet.",
        ],
    },
    "Tomato___Spider_mites_Two-spotted_spider_mite": {
        "display_name": "Tomato Spider Mites",
        "plant": "Tomato",
        "severity": "Medium",
        "description": (
            "Two-spotted spider mite (Tetranychus urticae) infestations cause stippling, "
            "bronzing, and yellowing of leaves due to cell damage from feeding. "
            "Webbing is visible on heavily infested plants. Mites thrive in hot, dry conditions "
            "and can rapidly build up populations, causing severe leaf damage and yield reduction."
        ),
        "remedies": [
            "Apply miticides (abamectin, bifenazate) or strong insecticidal soap sprays.",
            "Use predatory mites (Phytoseiulus persimilis) as biological control.",
            "Spray plants with a strong water jet to physically dislodge mites.",
            "Maintain adequate irrigation — drought-stressed plants are more susceptible.",
            "Avoid broad-spectrum insecticides that kill natural enemies of spider mites.",
        ],
    },
    "Tomato___Target_Spot": {
        "display_name": "Tomato Target Spot",
        "plant": "Tomato",
        "severity": "Medium",
        "description": (
            "Target Spot is caused by Corynespora cassiicola. "
            "Circular to irregular spots with concentric rings (giving a target-like appearance) develop on leaves. "
            "Lesions may coalesce and cause significant defoliation, and the disease can also affect fruit and stems."
        ),
        "remedies": [
            "Apply azoxystrobin, fluxapyroxad, or mancozeb fungicides preventatively.",
            "Improve canopy airflow through staking and pruning.",
            "Avoid excessive nitrogen fertilization.",
            "Remove infected leaves and dispose of crop debris after harvest.",
            "Use drip irrigation instead of overhead watering.",
        ],
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "display_name": "Tomato Yellow Leaf Curl Virus",
        "plant": "Tomato",
        "severity": "High",
        "description": (
            "Tomato Yellow Leaf Curl Virus (TYLCV) is transmitted by the silverleaf whitefly (Bemisia tabaci). "
            "Leaves curl upward and inward with yellow margins. Plants become stunted and bushy, "
            "and fruit production is severely reduced or stops. There is no cure once a plant is infected."
        ),
        "remedies": [
            "Control whitefly populations with imidacloprid or thiamethoxam systemic insecticides.",
            "Use reflective silver mulch to deter whiteflies.",
            "Install yellow sticky traps to monitor and reduce whitefly populations.",
            "Remove and destroy infected plants immediately to prevent spread.",
            "Plant TYLCV-resistant tomato varieties (e.g., Tyking, Shanty).",
        ],
    },
    "Tomato___Tomato_mosaic_virus": {
        "display_name": "Tomato Mosaic Virus",
        "plant": "Tomato",
        "severity": "High",
        "description": (
            "Tomato Mosaic Virus (ToMV) is a highly contagious virus spread primarily by contact (hands, tools). "
            "Leaves show a mosaic pattern of light and dark green patches, distortion, and crinkling. "
            "Fruit may be deformed with internal browning. The virus can survive in soil and plant debris for up to 2 years."
        ),
        "remedies": [
            "There is no cure. Remove and destroy infected plants immediately.",
            "Wash hands thoroughly with soap before handling plants.",
            "Disinfect all tools with 10% bleach solution between plants.",
            "Use ToMV-resistant seed (labeled Tm-2 resistance gene).",
            "Control aphids that may transmit the virus secondarily.",
        ],
    },
    "Tomato___healthy": {
        "display_name": "Healthy Tomato",
        "plant": "Tomato",
        "severity": "None",
        "description": (
            "The tomato plant appears healthy with deep green, compound leaves and no visible signs of disease or pest damage. "
            "Tomatoes need full sun, consistent watering, and well-drained, fertile soil for maximum productivity."
        ),
        "remedies": [
            "Apply calcium nitrate to prevent blossom-end rot.",
            "Stake or cage plants and train to 1–2 main stems for indeterminate varieties.",
            "Water consistently and deeply — avoid irregular watering that causes fruit cracking.",
            "Apply preventative fungicide sprays during wet, humid periods.",
        ],
    },
}

# Healthy class indices (for reference)
HEALTHY_CLASSES = [
    "Apple___healthy",
    "Blueberry___healthy",
    "Cherry_(including_sour)___healthy",
    "Corn_(maize)___healthy",
    "Grape___healthy",
    "Peach___healthy",
    "Pepper,_bell___healthy",
    "Potato___healthy",
    "Raspberry___healthy",
    "Soybean___healthy",
    "Strawberry___healthy",
    "Tomato___healthy",
]

# Disease severity colors (for UI)
SEVERITY_COLORS = {
    "None": "#22c55e",    # green
    "Low": "#84cc16",     # lime
    "Medium": "#f59e0b",  # amber
    "High": "#ef4444",    # red
}
