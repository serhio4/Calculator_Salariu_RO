import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Calculator Salariu RO", page_icon="💰")

st.title('Salary Tax Calculator RO')

tab1, tab2 = st.tabs(['Brut -> Net', 'Net -> Brut'])

with tab1:
    st.header("Află salariul tău NET!")

    salariu_brut = st.number_input('Introdu salariul tău brut (RON):', min_value=0, value=5000, step=100)

    if salariu_brut > 0:
        cas = salariu_brut * 0.25
        cass = salariu_brut * 0.10
        baza_impozabila = salariu_brut - cas - cass
        impozit = baza_impozabila * 0.10
        salariu_net = salariu_brut - cas - cass - impozit

        total_taxe = salariu_brut - salariu_net

        st.divider()

        c1, c2, c3 = st.columns(3)

        with c1:
            st.info('CAS')
            st.metric('25% din Salariul Brut', f'{cas:.1f} RON')

        with c2:
            st.warning('CASS')
            st.metric('10% din Salariul Brut', f'{cass:.1f} RON')

        with c3:
            st.error('Impozit')
            st.metric('10% din ce a ramas', f'{impozit:.1f} RON')

        col1, col2 = st.columns(2)

        with col1:
            st.metric(label='Salariul NET (în mână):', value=f'{salariu_net:.1f} RON')
        with col2:
            st.metric(label='Total taxe la stat:', value=f'{total_taxe:.1f} RON', delta=-total_taxe, delta_color='normal')

        st.subheader('Unde se duc banii tăi?')

        labels = ['Banii tai (NET)', 'Statul (Taxe)']
        sizes = [salariu_net, total_taxe]
        colors = ['green', 'red']
        explode = (0.1, 0)

        fig, ax = plt.subplots()

        ax.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
        ax.axis('equal')

        st.pyplot(fig, transparent=True)

with tab2:
    st.header('Ce salariu NET dorești?')
    st.info('Daca stii cat vrei NET, afla cat trebuie sa ceri Brut')

    net_dorit = st.number_input('Ce salar NET dorești? ', min_value=0, value=5000, step=100)

    if net_dorit > 0:
        brut_necesar = net_dorit / 0.585

        st.success(f"Ca să primești **{net_dorit} RON**, trebuie să negociezi un Brut de aproximativ:")
        st.markdown(f"#  {brut_necesar:.0f} RON")
        st.caption("*Calcul estimativ bazat pe taxarea standard de 41.5%")



