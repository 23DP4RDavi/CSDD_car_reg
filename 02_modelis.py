from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.inspection import permutation_importance
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.tree import DecisionTreeClassifier


CLEAN_PATH = Path(__file__).resolve().parent / "tirs.csv"
TEXT_COLUMNS = ["marka", "modelis"]
NUMBER_COLUMNS = ["izlaiduma_gads", "pasmasa"]
SEED = 42


def main():
    cars = pd.read_csv(CLEAN_PATH, dtype={column: str for column in TEXT_COLUMNS})
    features = cars[TEXT_COLUMNS + NUMBER_COLUMNS]
    target = cars["degviela"]

    # Stratifikācija saglabā degvielas klašu proporcijas, lai testā būtu arī elektroauto un hibrīdi.
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=0.2, random_state=SEED, stratify=target
    )

    # Katru marku un modeli pārveidojam par atsevišķu 0/1 pazīmi un skaitļus nododam kokam tieši.
    preprocessing = ColumnTransformer(
        [
            ("kategorijas", OneHotEncoder(handle_unknown="ignore"), TEXT_COLUMNS),
            ("skaitli", "passthrough", NUMBER_COLUMNS),
        ]
    )
    model = Pipeline(
        [
            ("sagatavosana", preprocessing),
            (
                "koks",
                DecisionTreeClassifier(
                    max_depth=16,
                    min_samples_leaf=5,
                    class_weight="balanced",
                    random_state=SEED,
                ),
            ),
        ]
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)

    # Bāzes līnija katrai testa rindai prognozē treniņa datos biežāko degvielas klasi.
    baseline = DummyClassifier(strategy="most_frequent").fit(x_train, y_train)
    baseline_accuracy = baseline.score(x_test, y_test)
    model_accuracy = accuracy_score(y_test, predictions)
    print(f"Treniņa rindas: {len(x_train):,} | Testa rindas: {len(x_test):,}")
    print(f"Modeļa precizitāte: {model_accuracy:.2%} | Bāzes līnija: {baseline_accuracy:.2%}")
    print(f"Starpība: {(model_accuracy - baseline_accuracy) * 100:+.2f} procentpunkti")

    # Sakārtojam sākotnējās kolonnas pēc precizitātes krituma, kad testa rindās pārjauc vienas kolonnas vērtības.
    importance = permutation_importance(model, x_test, y_test, n_repeats=3, random_state=SEED)
    ordered = pd.Series(importance.importances_mean, index=x_test.columns).sort_values(
        ascending=False
    )
    print("\nDivas svarīgākās kolonnas:")
    for column, decrease in ordered.head(2).items():
        print(f"  {column}: {decrease * 100:+.2f} procentpunkti")

    labels = sorted(target.unique())
    matrix = confusion_matrix(y_test, predictions, labels=labels)
    print("\nPareizas prognozes katrai faktiskajai klasei:")
    for label, correct, total in zip(labels, matrix.diagonal(), matrix.sum(axis=1)):
        print(f"  {label}: {correct:,}/{total:,} ({correct / total:.1%})")

    # Izvēlamies pirmo kļūdaino testa rindu reproducējamā secībā un izvadām tās pazīmes un abas atbildes.
    cases = x_test.assign(faktiska=y_test, prognoze=predictions).sort_index()
    mistakes = cases.loc[cases["faktiska"] != cases["prognoze"]]
    if not mistakes.empty:
        row_index = mistakes.index[0]
        print(f"\nKļūdas piemērs (tirs.csv datu rinda {row_index + 1}):")
        print(mistakes.iloc[0].to_string())


if __name__ == "__main__":
    main()
