import pandas as pd
from rich_ui import (
    increment_failures,
    show_movie,
    show_url,
    show_correct_movie,
    show_found_correct_movie,
    show_already_watched,
    show_marked_watched,
    show_watch_failed,
    show_slug_failed,
    show_searching_title,
    show_searching_year,
    show_no_search_results,
    show_no_search_results_year,
    show_movie_not_found,
    show_error,
)
from utils import (
    open_by_slug,
    verify_year,
    search_title,
    search_title_year,
    click_watch,
    save_progress,
    log_failure,
    is_already_watched,
)



def load_movies(csv_file="movies.csv"):

    df = pd.read_csv(csv_file)

    df = df.dropna(subset=["movie_name"])
    df = df.drop_duplicates(subset=["movie_name"])

    df["year"] = pd.to_datetime(df["release_date"]).dt.year

    movies = list(zip(df["movie_name"], df["year"]))

    return movies


def run_import(page, movies, start):

    for i, (title, year) in enumerate(movies[start:], start):

        try:
            show_movie(i + 1, len(movies), title, int(year))
             # Try opening the movie directly using its slug
            url = open_by_slug(page, title)

            show_url(url)
           # Verify the release year
            if verify_year(page, year):

                show_correct_movie()

                if is_already_watched(page):
                    show_already_watched()

                else:

                    if click_watch(page):
                        show_marked_watched()
                        
                    else:
                        show_watch_failed()

                        log_failure(title, year, "Watch button click failed", page.url)
                        increment_failures()
                save_progress(i + 1)
            else:
                show_slug_failed()
                show_searching_title()

                if not search_title(page, title):
                    show_no_search_results()

                    log_failure(title, year, "No search results", page.url)
                    increment_failures()

                    save_progress(i + 1)

                    continue

                if verify_year(page, year):

                    show_found_correct_movie()

                    if is_already_watched(page):
                        show_already_watched()
                          

                    else:
                        if click_watch(page):
                            show_marked_watched()

                        else:
                            show_watch_failed()
                            log_failure(title, year, "Watch button click failed", page.url)
                            increment_failures()
                        

                    save_progress(i + 1)

                else:
                    show_searching_year()

                    
                    if not search_title_year(page, title, year):
                        show_no_search_results_year()

                        log_failure(title, year, "No search results with year", page.url)
                        increment_failures()

                        save_progress(i + 1)

                        continue

                    if verify_year(page, year):

                        show_correct_movie()

                        if is_already_watched(page):
                            show_already_watched()

                        else:
                            if click_watch(page):
                                show_marked_watched()

                            else:
                                show_watch_failed()

                                log_failure(title, year, "Watch button click failed", page.url)
                                increment_failures()
                        save_progress(i + 1)

                    else:

                        show_movie_not_found()
                        log_failure(
                            title,
                            year,
                            "Could not match movie after slug, title and title+year search",
                            page.url
                        )
                        increment_failures()
                        save_progress(i + 1)
                        
        except Exception as e:
            
            show_error(title, year, e)
            log_failure(title, year, str(e), page.url)
            increment_failures()

            save_progress(i + 1)

            continue
