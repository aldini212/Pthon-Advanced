import requests
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Recipe & Ingredient Finder", page_icon="🍳", layout="wide"
)

st.title("🍳 Random Recipe & Ingredient Finder")
st.write(
    "Discover meals based on your main ingredient or pull a random recipe for dinner!"
)

# Sidebar for options
st.sidebar.header("Navigation")
choice = st.sidebar.radio(
    "Choose a mode:", ["Search by Ingredient", "Surprise Me (Random Meal)"]
)

# --- MODE 1: SEARCH BY INGREDIENT ---
if choice == "Search by Ingredient":
  st.subheader("Find Meals by Ingredient")
  ingredient_input = st.text_input(
      "Enter a main ingredient (e.g., *chicken*, *salmon*, *potato*, *tomato*):",
      "chicken",
  )

  if st.button("Search Recipes"):
    with st.spinner("Searching the kitchen..."):
      # API endpoint for ingredient search
      url = f"https://www.themealdb.com/api/json/v1/1/filter.php?i={ingredient_input.strip()}"
      response = requests.get(url)
      data = response.json()

      meals = data.get("meals")

      if meals:
        st.success(f"Found {len(meals)} recipes with '{ingredient_input}'!")

        # Display results in a grid of columns
        for i in range(0, len(meals), 3):
          cols = st.columns(3)
          for j in range(3):
            if i + j < len(meals):
              meal = meals[i + j]
              with cols[j]:
                st.image(meal["strMealThumb"], use_container_width=True)
                st.markdown(f"**{meal['strMeal']}**")
      else:
        st.warning(
            f"No recipes found for '{ingredient_input}'. Try another ingredient!"
        )

# --- MODE 2: RANDOM MEAL ---
elif choice == "Surprise Me (Random Meal)":
  st.subheader("Don't know what to cook? Let fate decide.")

  if st.button("Get Random Recipe 🎲"):
    with st.spinner("Chef is picking a recipe..."):
      url = "https://www.themealdb.com/api/json/v1/1/random.php"
      response = requests.get(url)
      data = response.json()

      meal = data["meals"][0]

      # Display recipe details nicely
      st.header(meal["strMeal"])
      col1, col2 = st.columns([1, 2])

      with col1:
        st.image(meal["strMealThumb"], use_container_width=True)
        st.markdown(f"**Category:** {meal['strCategory']}")
        st.markdown(f"**Area/Cuisine:** {meal['strArea']}")
        if meal.get("strYoutube"):
          st.markdown(
              f"[Watch Video Tutorial]({meal['strYoutube']})", unsafe_allow_html=True
          )

      with col2:
        st.subheader("Ingredients")
        # The API lists up to 20 ingredients and measures separately
        for i in range(1, 21):
          ingredient = meal.get(f"strIngredient{i}")
          measure = meal.get(f"strMeasure{i}")
          if ingredient and ingredient.strip():
            st.text(f"- {measure} {ingredient}")

      st.subheader("Instructions")
      st.write(meal["strInstructions"])

else:
      hottest_idx = df["Temperature"].idxmax()
      coldest_idx = df["Temperature"].idxmin()

      hottest_temp = df.loc[hottest_idx, "Temperature"]
      coldest_temp = df.loc[coldest_idx, "Temperature"]

      date_col = "Date" if "Date" in df.columns else None
      hottest_label = (
          df.loc[hottest_idx, date_col] if date_col else hottest_idx
      )
      coldest_label = (
          df.loc[coldest_idx, date_col] if date_col else coldest_idx
      )

      st.write(f"Hottest Day ({hottest_label}): {hottest_temp} °C")
      st.write(f"Coldest Day ({coldest_label}): {coldest_temp} °C")

except FileNotFoundError:
  st.error("Average.csv file not found.")
except Exception as e:
  st.error(f"An error occurred: {e}")