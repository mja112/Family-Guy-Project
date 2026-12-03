# Who Is Family Guy? 🎬

### Exploring IMDb Ratings, Viewership, Writers, and Weather with Python

**Author:** Mahdis Jafari  
**Institution:** UiT The Arctic University of Norway  
**Year:** 2026  
**Repository:** [mja112/Family-Guy-Project](https://github.com/mja112/Family-Guy-Project)

## Project Overview

Is *Family Guy* past its prime? Does a bigger audience mean better ratings? Who is *Family Guy*—or perhaps *Family Gal*? And can a cloudy day predict a bad review? ☁️

This data visualization project explores **400 episodes across Seasons 1–21** of *Family Guy*. It uses Python to investigate IMDb ratings, US television viewership, writing credits, and historical cloud coverage in Providence, Rhode Island.

The project is presented primarily as a **Jupyter Notebook**, with the Python code, visualization experiments, explanations of plot choices, and interpretations together in one place. Instead of showing only final figures, the notebook documents how the visualizations were developed and why some alternatives were preferred over others.

**Explore the analysis:**

- [Jupyter Notebook — `Family_Guy_Analysis.ipynb`](Family_Guy_Analysis.ipynb)
- [PDF report — `Family_Guy_Analysis.pdf`](Family_Guy_Analysis.pdf) *(available after the finished PDF is added to this repository)*
- [Standalone Python script — `Family_guy_project.py`](Family_guy_project.py) *(an earlier script version; the notebook documents the latest visualization choices)*

## Research Questions and Main Findings

| Research question | Main finding | Selected visualization |
| --- | --- | --- |
| **RQ1 — A Lasting Hit or Past Its Prime?** How have average IMDb ratings changed across seasons? | Ratings generally decreased in later seasons, with fluctuations. Season 2 averaged **7.60**; Season 21 averaged **6.75**. | **Line plot** of season means with a ±1 standard-deviation band |
| **RQ2 — A Crowd-Pleaser?** Is viewership associated with IMDb ratings? | The episode-level Pearson correlation was **r = 0.531** (**399 episodes**). The correlation between season averages was **r = 0.768** (**21 seasons**). | **Episode-level scatter plot**, colored by season, with an overall regression line |
| **RQ3 — Who Is Family Guy?** Which writing credits have the highest mean IMDb ratings among those with at least 10 rated episodes? | **Cherry Chevapravatdumrong** ranked first (**7.26**, 17 episodes), closely followed by **Mark Hentemann** (**7.25**, 20 episodes). A *Family Gal* plot twist! 💗 | **Horizontal box plot**; pink shades indicate mean ratings |
| **RQ4 — Cloudy With a Chance of Bad Ratings?** Is cloud coverage on episode air dates associated with IMDb ratings? | Little to no linear association (**r ≈ 0.03**) using Providence cloud-cover data. | **Episode-level scatter plot**, colored by season, with a regression line |

These are **descriptive, observational findings**, not evidence that one factor causes another. In particular, season-average and episode-level correlations describe different units of analysis.

## How the Visualizations Developed

The notebook includes the Python code and explanations for the intermediate plots as well as the final choices:

1. **RQ1:** A bar chart made it possible to compare seasons, but a line plot better highlighted changes across the ordered seasons. A shaded band added information about the variation in episode ratings within each season.
2. **RQ2:** I compared an episode-level scatter plot, a hexbin plot, and a season-average scatter plot. The season-average plot inspired a final **episode-level scatter plot with season colors and a regression line**, retaining information about individual episodes. The hexbin plot was useful for showing concentrations of overlapping points.
3. **RQ3:** A horizontal bar chart ranked writing credits clearly, but their average ratings were very similar. I chose a **box plot** to show the median, spread, and potential outliers as well as mean-rating rank through a pink color scale.
4. **RQ4:** A bar chart comparing four cloudiness groups answered the question at a summary level. I chose a **scatter plot** because it preserved each episode's exact cloud-cover percentage, showed its season, and displayed the overall linear trend.

### Final Visualizations

#### RQ1 — A Lasting Hit or Past Its Prime?

The red line shows the mean IMDb rating by season; the purple band shows **±1 standard deviation within each season** (not a confidence interval).

![Family Guy average IMDb ratings across seasons with standard deviation](figures/imdb_ratings_by_season.png)

#### RQ2 — A Crowd-Pleaser?

**Final figure:** One dot per episode, colored by season; the red line summarizes the overall episode-level association (**r = 0.531**).

![Family Guy US viewership and IMDb rating by episode, colored by season](figures/viewership_vs_ratings_episodes.png)

**Earlier experiment:** One dot per season, using average viewership and average rating (**r = 0.768**). This plot is retained for comparison because aggregation makes the pattern easier to view but hides variation between episodes.

![Season-average US viewership and IMDb rating](figures/viewership_vs_ratings.png)

#### RQ3 — Who Is Family Guy? (Or Family Gal?) 💗

The box plot compares the distributions of ratings for the **10 highest-ranked writing-credit entries with at least 10 rated episodes**. The line inside each box represents the **median**; darker pink indicates a **higher mean IMDb rating**. Writing credits are analyzed as recorded text entries, without separating individual co-writers.

![IMDb ratings by writing credit with pink mean-rating gradient](figures/writer_ratings.png)

#### RQ4 — Cloudy With a Chance of Bad Ratings? ☁️

Each point is an episode, placed according to historical cloud coverage in Providence on its original air date and its IMDb rating. Season colors and the red regression line provide additional context. The observed linear correlation was close to zero (**r ≈ 0.03**).

![Historical cloud cover and Family Guy IMDb ratings by episode](figures/cloud_cover_vs_ratings.png)

## Data Sources

**Family Guy episode dataset**

- Source: [*Family Guy Dataset* by Sourav Banerjee on Kaggle](https://www.kaggle.com/datasets/iamsouravbanerjee/family-guy-dataset)
- File in this repository: [`Family Guy Dataset.csv`](Family%20Guy%20Dataset.csv)
- Contains 400 rows and 21 original columns, including season, episode title, original air date, writing credit, IMDb rating, and US television viewership.
- One episode lacks a viewership value, so the RQ2 episode-level analysis uses 399 complete observations.

**Historical weather**

- Source: [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api)
- Measure: daily mean cloud cover (`cloud_cover_mean`), matched to episode air dates.
- Location: Providence, Rhode Island (**41.824, −71.412**), used as a geographical proxy for fictional Quahog.
- The API is queried when the notebook runs, so an internet connection is needed.

## How to Run the Project

This project was developed using **Python, Visual Studio Code, and Anaconda**.

1. Download or clone this repository and open the **main project folder** in VS Code.
2. Select a Python environment with Jupyter support.
3. Install the required libraries, if needed:

   ```bash
   python -m pip install pandas numpy matplotlib seaborn requests ipykernel
   ```

4. Open [`Family_Guy_Analysis.ipynb`](Family_Guy_Analysis.ipynb) in VS Code.
5. Choose the Python kernel, then click **Run All**. The notebook loads the CSV, explores and cleans the data, retrieves historical weather data, and renders the plots and commentary.
6. Ensure the notebook's working directory is the repository folder containing `Family Guy Dataset.csv`; the notebook uses `Path.cwd()` to locate it. Saved figures go into the `figures/` folder.

**Note:** The standalone `.py` script is included, but the **notebook contains the most recent visualization experiments and decisions**.

## Interpretation and Limitations

IMDb ratings reflect the opinions of people who choose to submit ratings and may not represent all viewers. Ratings and viewership may both change across seasons. The writing-credit comparison uses exact dataset entries; co-authored episodes are not divided among individual writers. Providence cloud cover on an episode's air date is not the weather experienced by every viewer, and IMDb ratings may have been submitted at a later date. Correlations do not establish causation. The analysis describes observed patterns rather than performing formal statistical hypothesis tests.

## Use of Artificial Intelligence (AI)

[OpenAI ChatGPT](https://chatgpt.com/) (2026) was used as a learning and development aid during this project. Assistance included explaining Python concepts, providing code examples, troubleshooting errors, organizing code and documentation, comparing visualization approaches, and helping write explanations and interpretations.

The author selected the research questions, evaluated visualization alternatives, made presentation decisions, and reviewed the submitted work. The author takes responsibility for the code, figures, interpretations, and documentation.

## Author

**Mahdis Jafari**  
PhD student, UiT The Arctic University of Norway  
GitHub: [@mja112](https://github.com/mja112)

## Contributing

Suggestions and improvements are welcome. To propose a change, [open an issue](https://github.com/mja112/Family-Guy-Project/issues) or submit a pull request.

## License

The project code is released under the **GNU General Public License v3.0 (GPL-3.0)**. See [LICENSE](LICENSE). The dataset, third-party content, and external data services remain subject to their respective licenses and terms.

## How to Cite This Project

Jafari, M. (2026). *Who Is Family Guy? Exploring IMDb ratings, viewership, writers, and weather with Python* [Jupyter Notebook and Python project]. GitHub. https://github.com/mja112/Family-Guy-Project
