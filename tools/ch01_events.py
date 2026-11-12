#!/usr/bin/env python3
"""The event register of chapter 01: every event as an event page, seven fields each.

The brief's part 8 fixes seven fields: why, how, who, what happened, outcome, cost, and what
survives. The ledger B rows already carry the first three and the outcome; this module adds
the two that cost the chapter its credibility when they are missing, the cost and the
survival, together with the exam line and the register each event belongs to.

Three registers, and every event belongs to exactly one:
    station    the event that caused a statute is told at the station for that statute
    movement   an event that changed the argument without producing a statute
    madhya pradesh   the state's own line

    python3 tools/ch01_events.py                 # write 28-event-register.csv
    python3 tools/ch01_events.py --count         # rows by register and by word budget
"""
import argparse
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
OUT = os.path.join(ROOT, 'polity', 'work', '01', '28-event-register.csv')
sys.path.insert(0, HERE)
import ch01_ledgers as L  # noqa: E402

# id: (register, cost, survives, exam line, picture)
# The register is where the event is told; the cost is who paid and how many; the survival
# is an article, an institution, or the word nothing, because an event that leaves nothing
# is still worth telling and must not pretend otherwise.
DETAIL = {
    'B01': ('movement', 'Martial law; several thousand Santhal killed; the villages of the '
            'Rajmahal hills burnt', 'The Santhal Parganas as a separate district, and the '
            'tenancy protection that follows in 1908. No article.',
            'The Santhal rising is the first peasant revolt against the revenue system and the '
            'first to win a district boundary.',
            'a village assembly in the Rajmahal hills at dawn'),
    'B02': ('movement', 'Planters’ lawsuits, arrests, and the cost of a season sown against '
            'the contract', 'Act V of 1862 on advances, and the end of indigo as a forced crop '
            'in Bengal by 1865. No article.',
            'Indigo shows that a rent strike with a lawyer behind it can beat a planter.',
            'the indigo vats at dusk, a ryot and a planter'),
    'B03': ('movement', 'Rent withheld, prosecutions, and the cost of litigation carried by '
            'subscription', 'The Bengal Tenancy Act 1885, which gives the occupancy right a '
            'statute. Article 31A is its remote descendant.',
            'Pabna is where the occupancy ryot becomes a legal person.',
            'a village meeting with a rent book on the ground'),
    'B04': ('movement', 'Bond records burnt, prosecutions, and the cost of a famine year',
            'The Deccan Agriculturists’ Relief Act 1879; Article 31A on agrarian reform.',
            'The Deccan riots turned debt into a subject a commission could report on.',
            'a moneylender’s house and a crowd at the bond chest'),
    'B05': ('movement', 'About four hundred killed, Birsa Munda dead in Ranchi jail in 1900',
            'The Chotanagpur Tenancy Act 1908, and the Fifth Schedule of 1950 for the '
            'scheduled areas.',
            'Birsa’s Ulgulan is the reason the Fifth Schedule exists.',
            'a hill clearing with a drum and a Munda family'),
    'B06': ('movement', 'Boycott losses borne by the small trader; students expelled; '
            'about fifty killed in the 1905 to 1908 agitation',
            'The annulment of 1911, and the method of boycott that 1920 inherits. '
            'Article 19(1)(b) is the right to assemble and the right to boycott is not in it.',
            'Swadeshi invents the boycott, and every later movement uses it.',
            'a Calcutta street with a bonfire of foreign cloth'),
    'B07': ('station', 'Nothing at once; the cost is paid in 1947, in a partition drawn on '
            'the electorate of 1909',
            'The separate electorate of 1909, refused by Article 325 and by the Poona Pact’s '
            'reserved seats.',
            'The Simla deputation is thirty five men asking for a minority’s guarantee, and '
            'the guarantee becomes a division.',
            'a Viceregal room in Simla with an address being read'),
    'B08': ('movement', 'Nothing at its founding', 'A party that governs Pakistan after 1947. '
            'No article.',
            'A party founded in 1906 as a loyal opposition ends by demanding a state.',
            'a hall in Dhaka with a resolution on the table'),
    'B09': ('movement', 'The party split, and two decades of divided effort',
            'The reunions of 1916, and the mass method that the extremists win in the end.',
            'Surat is where the Congress chooses method over petition.',
            'a pandal at Surat with two groups and a shoe'),
    'B10': ('station', 'Weightage conceded by the Congress, and separate electorates written '
            'into the Act of 1919',
            'The Government of India Act 1919, and the communal award of 1932 which the Pact '
            'of 1916 had made thinkable.',
            'Lucknow 1916 is the high point of Hindu Muslim agreement, and it is an agreement '
            'to divide seats.',
            'two delegations at one table, Lucknow'),
    'B11': ('movement', 'Internment of Besant in 1917; Tilak’s prosecution and the cost of '
            'two leagues run on subscriptions',
            'The Montagu declaration of August 1917, and dyarchy in 1919. Article 19.',
            'Home Rule converts a demand for reform into a demand for self government.',
            'a Madras meeting with a Home Rule board'),
    'B12': ('station', 'Hartals broken by arrest; the Punjab under martial law',
            'The Rowlatt Act, and Article 22 as the answer to preventive detention.',
            'Rowlatt is the statute that makes the difference between reform and repression '
            'visible.',
            'a Calcutta street empty at a hartal, one closed shop'),
    'B13': ('station', '379 named dead in the official figure, over a thousand in the '
            'Congress’s count; the wounded uncounted',
            'The Hunter Committee, the Commons debate of 1920, and the Non Cooperation '
            'movement. Article 21.',
            'Jallianwala is the moment the 1919 Act loses its Indian support.',
            'a walled ground with one narrow exit, seen from above'),
    'B14': ('station', 'Internment of the Ali brothers, and the cost of a campaign that ends '
            'in 1924 with the caliphate abolished',
            'The alliance with the Congress, and the mass base that Non Cooperation uses. '
            'No article.',
            'Khilafat is why a pan Islamic grievance and a national one could be fought '
            'together, and why they parted.',
            'a gathering under a green canopy and a Khilafat flag'),
    'B15': ('station', 'About sixty thousand arrested by 1922; the movement stopped by its own '
            'leader',
            'The failure of dyarchy, the Simon Commission, and the Round Tables. Article 19.',
            'Non Cooperation is the first movement the Congress can call off, which is the '
            'proof it controls it.',
            'a bonfire of foreign cloth in a Bombay maidan'),
    'B16': ('station', 'Twenty three policemen killed; twenty two hanged, and many transported',
            'The withdrawal of the movement at Bardoli on 12 February 1922.',
            'Chauri Chaura is the argument about whether a mass movement can be disciplined.',
            'a police station burning in a village square'),
    'B17': ('movement', 'Rent seized, cattle taken, leaders jailed',
            'The Oudh Rent Act 1921, which is a partial answer. Article 31A.',
            'The Eka is where the kisan sabha becomes a form of action.',
            'a rent collector facing an empty village'),
    'B18': ('movement', 'About ten thousand dead, by the official figure; the Moplah '
            'Outrages Act and mass prosecutions',
            'The tenancy reform of 1929 in Malabar. No article.',
            'Moplah shows a peasant grievance and a religious cause in one rising, and the '
            'price of their joining.',
            'a Malabar tenancy house with a mosque behind'),
    'B19': ('movement', 'Alluri Sitarama Raju killed in 1924; villages burned in the agency',
            'The agency administration, and the forest law unchanged. The Fifth Schedule.',
            'Rampa is the tribal rising that the Congress did not lead.',
            'a forest track in the Godavari hills with a small band'),
    'B20': ('station', 'Prosecution, a fine refused, and the cost of a season’s indigo',
            'The Champaran Agrarian Act 1918, and the method of inquiry by a leader on the '
            'ground. Article 31A.',
            'Champaran is where satyagraha is tried in India, and it works.',
            'a planter’s bungalow and a village beyond it, dawn'),
    'B21': ('movement', 'Revenue withheld, land attached, cattle seized',
            'The Bombay revenue settlement of 1918, and the method that Bardoli repeats in 1928.',
            'Kheda is the first no revenue campaign won by negotiation.',
            'a Gujarat village with a revenue notice on a door'),
    'B22': ('station', 'About sixty thousand arrested; two hundred and fifty thousand arrested '
            'across the movement by 1932',
            'The Round Tables, the 1935 Act, and Article 19.',
            'The salt march is the moment a tax on a necessity becomes a claim to sovereignty.',
            'a beach at Dandi with a handful of salt'),
    'B23': ('station', 'Hundreds wounded; Naidu and Imam Sahib arrested',
            'The Irwin Gandhi pact of 1931, and the Round Tables.',
            'Dharasana is the answer to the argument that non violence cannot face a lathi.',
            'a line of satyagrahis walking towards a police cordon'),
    'B24': ('station', 'The Congress absent from the first conference, and the minorities '
            'settling nothing',
            'The White Paper of 1933, the Joint Select Committee, and the 1935 Act.',
            'Three conferences produce one Act and no agreement.',
            'a long table in London with princes and delegates'),
    'B25': ('movement', 'Lajpat Rai dies of the injuries of 30 October 1928; hundreds hurt in '
            'the lathi charges',
            'The Nehru Report of 1928, and the demand for dominion status. Article 326.',
            'The Simon boycott unites the parties on one demand, which is why the 1929 Lahore '
            'session can ask for Purna Swaraj.',
            'a railway platform with black flags and a crowd'),
    'B26': ('movement', 'The mission fails; the Congress and the League both refuse; the cost '
            'is 1942 and the arrests',
            'The Quit India resolution, and the transfer of 1947.',
            'Cripps is the last offer the Congress could have accepted and did not.',
            'a Delhi room with a typed plan and three delegates'),
    'B27': ('movement', 'About a thousand killed in the first weeks; sixty thousand in jail by '
            'the end of 1942',
            'The transfer of power, and Article 19.',
            'Quit India is a mass rising without leaders, which is why it could not be called '
            'off.',
            'a Bombay maidan with a resolution and a raised hand'),
    'B28': ('station', 'The Cabinet Mission fails; partition follows; the cost is a million '
            'dead',
            'The Indian Independence Act 1947, and Article 395.',
            'The Cabinet Mission’s three tier plan is the last attempt to keep India whole.',
            'three delegates at a table with a map of the provinces'),
    'B29': ('movement', 'The accused convicted and then released; the cost is the army’s '
            'loyalty, which is the point',
            'The Naval and army unrest of 1946, and the decision to leave.',
            'The INA trials turn a defeated army into a national argument.',
            'a courtroom at the Red Fort with three accused'),
    'B30': ('movement', 'About two hundred and fifty ratings killed or wounded; the leaders '
            'tried and the demands conceded in part',
            'The decision to leave, and Article 33 on the armed forces.',
            'The RIN mutiny is the last, and the one the British remembered.',
            'a naval jetty at Bombay with a flag at half mast'),
    'B31': ('movement', 'Nothing but the subscriptions of its members',
            'The Indian National Congress of 1885, which inherits its method.',
            'The Indian Association is the first all India platform and the reason 1885 was '
            'possible.',
            'a Calcutta hall with a petition on the table'),
    'B32': ('movement', 'A vow of poverty, and a salary of one hundred and twenty five rupees',
            'The Servants of India Society’s members, who draft and argue for the next thirty '
            'years. Article 51A.',
            'Gokhale’s society is the model of the full time political worker.',
            'a small room in Poona with nineteen men standing'),
    'B33': ('movement', 'The non Brahmin elite gets office; the cost is a caste division '
            'written into the administration',
            'The communal G.O. of 1921, and the reservation that Article 15(4) permits.',
            'The Justice Party is where caste becomes a category of administration.',
            'a Madras office with a communal order on the desk'),
    'B34': ('movement', 'Periyar jailed; the movement’s newspaper seized repeatedly',
            'Article 17, and the temple entry law of 1939. The Dravidian parties later.',
            'Self Respect is the argument that caste is the first inequality, before the '
            'British one.',
            'a Tamil street meeting with a paper being read'),
    'B35': ('movement', 'The cost is paid after 1947, by the politics of the two nation '
            'argument',
            'The Assembly’s refusal of a communal electorate, and Article 25.',
            'The Mahasabha shows what the Congress’s secular claim was answering.',
            'a sabha meeting with a saffron flag'),
    'B36': ('movement', 'The socialists jailed in 1940 and 1942 with the rest',
            'The Karachi resolution of 1931, and Articles 38 and 39.',
            'The Congress Socialists are why economic rights enter the Congress’s programme.',
            'a group of young men with a typed programme'),
    'B37': ('movement', 'Bose expelled, then under house arrest, then gone in 1941',
            'The INA, and the argument about armed struggle.',
            'Tripuri is where the Congress chooses the committee over the president.',
            'a pandal at Tripuri with a divided house'),
    'B38': ('station', 'Nothing: the chamber meets, and the federation it was meant to join '
            'never assembles',
            'Part II of the 1935 Act, never brought into force, and Article 1 on the territory '
            'of the Union.',
            'The princes are the reason the 1935 federation fails.',
            'a durbar of princes in Delhi'),
}

COLS = ['id', 'register', 'date', 'place', 'why', 'how', 'who', 'what_happened', 'outcome',
        'cost', 'survives', 'instrument', 'picture', 'exam_line', 'evidence', 'status']


def rows():
    out = []
    for r in L.LEDGER_B:
        det = DETAIL.get(r['id'])
        if not det:
            raise SystemExit(f'no detail for {r["id"]}: every event needs cost and survival')
        register, cost, survives, exam, picture = det
        out.append({'id': r['id'], 'register': register, 'date': r['date'],
                    'place': r['place'], 'why': r['grievance'], 'how': r['form'],
                    'who': r['actors'], 'what_happened': r['demand'],
                    'outcome': r['conceded'], 'cost': cost, 'survives': survives,
                    'instrument': r['instrument'], 'picture': picture,
                    'exam_line': exam, 'evidence': '', 'status': 'unverified'})
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--count', action='store_true')
    a = ap.parse_args(argv[1:])
    rs = rows()
    if a.count:
        from collections import Counter
        print('rows:', len(rs))
        print('by register:', dict(Counter(r['register'] for r in rs)))
        print('at 600 words (statute followed):',
              sum(1 for r in rs if r['register'] == 'station'))
        print('at 300 words (local action):',
              sum(1 for r in rs if r['register'] == 'movement'))
        return 0
    # carry the ledger's verification across, where it exists
    import json
    idx = {}
    idx_path = os.path.join(ROOT, 'polity', 'work', '01', 'tier1-index.json')
    if os.path.exists(idx_path):
        idx = json.load(open(idx_path))
    for r, src in zip(rs, L.LEDGER_B):
        hit = idx.get(src.get('verify', ''), {})
        if hit:
            label = next(iter(hit))
            r['evidence'] = f'{label}, p. {hit[label]}'
            r['status'] = 'verified'
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=COLS)
        w.writeheader()
        for r in rs:
            w.writerow(r)
    print(f'wrote {os.path.relpath(OUT, ROOT)}: {len(rs)} event pages')
    from collections import Counter
    print('by register:', dict(Counter(r['register'] for r in rs)))
    print('verified:', sum(1 for r in rs if r['status'] == 'verified'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
