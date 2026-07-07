import plotly.express as px


def bar_chart(df, x, y, title):

    fig = px.bar(
        df,
        x=x,
        y=y,
        text_auto=True,
        title=title
    )

    fig.update_layout(
        xaxis_title=x,
        yaxis_title=y
    )

    return fig


def pie_chart(df, names, values=None, title=""):

    fig = px.pie(
        df,
        names=names,
        values=values,
        hole=0.45,
        title=title
    )

    return fig


def histogram(df, column, title):

    fig = px.histogram(
        df,
        x=column,
        nbins=30,
        title=title
    )

    return fig


def box_plot(df, x, y, title):

    fig = px.box(
        df,
        x=x,
        y=y,
        title=title
    )

    return fig


def scatter(df, x, y, color, title):

    fig = px.scatter(
        df,
        x=x,
        y=y,
        color=color,
        title=title
    )

    return fig