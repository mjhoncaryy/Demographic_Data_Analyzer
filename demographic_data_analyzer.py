import pandas as pd


def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv('https://raw.githubusercontent.com/freeCodeCamp/boilerplate-demographic-data-analyzer/main/adult.data.csv')

    # --- Q1: Race counts ---
    race_count = df['race'].value_counts()

    # --- Q2: Average age of men ---
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # --- Q3: Percentage with Bachelor's degree ---
    percentage_bachelors = round(
        (df['education'] == 'Bachelors').sum() / len(df) * 100, 1
    )

    # --- Q4 & Q5: Advanced education vs salary ---
    advanced_education = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])

    # % of people WITH advanced education earning >50K
    higher_education_rich = round(
        (df[advanced_education]['salary'] == '>50K').sum()
        / advanced_education.sum()
        * 100,
        1,
    )

    # % of people WITHOUT advanced education earning >50K
    lower_education_rich = round(
        (df[~advanced_education]['salary'] == '>50K').sum()
        / (~advanced_education).sum()
        * 100,
        1,
    )

    # --- Q6: Minimum hours worked per week ---
    min_work_hours = df['hours-per-week'].min()

    # --- Q7: % of min-hour workers earning >50K ---
    min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_percentage = round(
        (min_workers['salary'] == '>50K').sum() / len(min_workers) * 100, 1
    )

    # --- Q8: Country with highest % earning >50K ---
    country_salary = df.groupby('native-country')['salary'].apply(
        lambda x: round((x == '>50K').sum() / len(x) * 100, 1)
    )
    highest_earning_country = country_salary.idxmax()
    highest_earning_country_percentage = country_salary.max()

    # --- Q9: Most popular occupation for >50K earners in India ---
    top_IN_occupation = (
        df[(df['native-country'] == 'India') & (df['salary'] == '>50K')][
            'occupation'
        ]
        .value_counts()
        .idxmax()
    )

    # ---- Print results (for development/testing) ----
    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(
            f"Percentage with higher education that earn >50K: {higher_education_rich}%"
        )
        print(
            f"Percentage without higher education that earn >50K: {lower_education_rich}%"
        )
        print(f"Min work time: {min_work_hours} hours/week")
        print(
            f"Percentage of rich among those who work fewest hours: {rich_percentage}%"
        )
        print(
            "Country with highest percentage of rich:", highest_earning_country
        )
        print(
            f"Highest percentage of rich people in country: {highest_earning_country_percentage}%"
        )
        print(
            "Top occupations in India for those earning >50K:", top_IN_occupation
        )

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation,
    }