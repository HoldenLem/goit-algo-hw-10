import pulp


def optimize_productivity():
    model = pulp.LpProblem("Maximize_Production", pulp.LpMaximize)

    lemonade = pulp.LpVariable('lemonade', lowBound=0, cat='Integer')
    fruit_juice = pulp.LpVariable('fruit_juice', lowBound=0, cat='Integer')

    model += lemonade + fruit_juice

    model += 2 * lemonade + 1 * fruit_juice <= 100
    model += 1 * lemonade <= 50
    model += 1 * lemonade <= 30
    model += 2 * fruit_juice <= 40

    model.solve()

    print("Лимонад:", lemonade.varValue)
    print("Фруктовий сік:", fruit_juice.varValue)
    print("Максимум продуктів:", pulp.value(model.objective))


def main():
    optimize_productivity()


if __name__ == "__main__":
    main()
