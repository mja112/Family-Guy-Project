# Family-Guy-Project
This is my first repository for data visualization course
# Who Is Family Guy?
### Exploring television ratings through data visualization in Python

## Project Overview

This project explores episode-level data from the animated television series *Family Guy*, using Python to investigate patterns in IMDb ratings, television viewership, and creative contributors.

The project investigates four main research questions:

1. **A Lasting Hit or Past Its Prime?** How have IMDb ratings changed across seasons?
2. **A Crowd-Pleaser?** Is there a relationship between US television viewership and IMDb ratings?
3. **Who Is Family Guy?** Which writers and directors are associated with higher-rated episodes?
4. **Cloudy With a Chance of Bad Ratings?** Is historical cloud coverage in Rhode Island associated with episode IMDb ratings?

The main objective is to explore how different data visualization techniques can help answer different research questions.

The analysis uses Python, Pandas, Matplotlib, Seaborn, and historical weather data retrieved through the Open-Meteo API.

## Dataset

The project uses an episode-level dataset from the animated television series *Family Guy*.

The dataset contains information about individual episodes, including:

- Season and episode numbers
- Episode titles and original air dates
- Writers and directors
- IMDb ratings
- US television viewership (in millions)
- Additional production information

**Dataset source:** [Family Guy Dataset by Sourav Banerjee — Kaggle](https://www.kaggle.com/datasets/iamsouravbanerjee/family-guy-dataset)

**File:** `Family Guy Dataset.csv`

### Additional Data: Historical Weather

Historical cloud coverage data is retrieved using the [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api).

The weather data represents Providence, Rhode Island, near the fictional location of Quahog, where *Family Guy* takes place.

Weather observations are matched to episodes using their original air dates.
## How to Run the Project

This project was developed using Python in Visual Studio Code, with Anaconda as the Python environment.

### Requirements

The following Python libraries are used:

- `pandas` — for reading, cleaning, and analyzing data.
- `matplotlib` — for creating visualizations.
- `seaborn` — for statistical visualizations such as box plots.
- `requests` — for retrieving historical weather data through the Open-Meteo API.

### Running the Analysis

1. Download or clone this GitHub repository.
2. Install Python and the required libraries.
3. Open the project folder in Visual Studio Code.
4. Open `Family_guy_project.py`.
5. Run the Python script.

The script reads `Family Guy Dataset.csv`, cleans the data, retrieves historical weather information from Open-Meteo, and generates visualizations.

An internet connection is required to retrieve the weather data from the API.
## License

The Python code in this project is licensed under the GNU General Public License v3.0 (GPL-3.0).

This open-source license allows others to use, modify, and share the code, provided they follow the terms of the license.

See the [LICENSE](LICENSE) file for details.

The Family Guy dataset and any third-party materials remain subject to their original licenses and terms of use.
## Author

This project was developed by Mahdis Jafari, a PhD student at UiT The Arctic University of Norway, as part of a course in data visualization using Python.

GitHub: [mja112](https://github.com/mja112)


### AI Assistance

OpenAI's ChatGPT (2026) was used as a learning and development aid throughout this project.

AI assistance included:

- Explaining Python programming concepts and libraries.
- Providing examples of Python code and helping troubleshoot errors.
- Suggesting and comparing different data visualization techniques.
- Assisting with code organization and documentation.
- Supporting the interpretation and presentation of results.

The research questions, selection of final visualizations, and interpretation of findings were done by the author. The author reviewed, adapted, and tested the code and takes responsibility for the final project.

**AI tool:** [ChatGPT by OpenAI](https://chatgpt.com/)
## Contributing

Suggestions and improvements are welcome.

To suggest a change, please open an issue or submit a pull request through this GitHub repository.

## How to Cite This Project

If you use or refer to this project, please acknowledge the author and provide a link to the GitHub repository.

Suggested citation:

Jafari, M. (2026). *Who Is Family Guy? Exploring television ratings through data visualization in Python* [Python project]. GitHub. https://github.com/mja112/Family-Guy-Project
## Example Visualizations

### A Lasting Hit or Past Its Prime?

The figure shows average IMDb ratings across Family Guy seasons.
The shaded area represents one standard deviation above and below
the mean, illustrating variation in episode ratings within each season.

![IMDb ratings by season](figures/imdb_ratings_by_season.png)

### Figure 2: A Crowd-Pleaser?

This scatter plot explores the relationship between average US television
viewership and average IMDb ratings across Family Guy seasons.

Each dot represents one season. The color spectrum indicates season number,
with darker colors representing later seasons. The red trend line summarizes
the overall relationship.

![Average viewership vs IMDb ratings](figures/viewership_vs_ratings.png)

### Figure 3: Who Is Family Guy?

This box plot compares IMDb ratings associated with the ten highest-rated
writing credits that have at least ten rated episodes.

The boxes show how episode ratings vary, while darker shades of pink
indicate higher average IMDb ratings.

![IMDb ratings by writer](figures/writer_ratings.png)

### Figure 4: Cloudy With a Chance of Bad Ratings?

This scatter plot investigates whether historical cloud coverage in
Providence, Rhode Island, on episode air dates is associated with IMDb ratings.

Each dot represents one episode. A red linear trend line and the Pearson
correlation coefficient help illustrate the relationship.

![Cloud coverage vs IMDb ratings](figures/cloud_cover_vs_ratings.png)
