"""World Rulers Database."""
from dataclasses import dataclass

@dataclass
class Ruler:
    name:str; country:str; dynasty:str; reign_start:int; reign_end:int; born:int; title:str
    @property
    def reign_years(self): return self.reign_end-self.reign_start
    @property
    def age_at_accession(self): return self.reign_start-self.born

RULERS=[
 Ruler("Ramesses II","Egypt","19th Dynasty",-1279,-1213,-1303,"Pharaoh"),
 Ruler("Alexander the Great","Macedon","Argead",-336,-323,-356,"King"),
 Ruler("Qin Shi Huang","China","Qin",-221,-210,-259,"First Emperor"),
 Ruler("Augustus","Rome","Julio-Claudian",-27,14,-63,"Emperor"),
 Ruler("Ashoka","India","Maurya",-268,-232,-304,"Emperor"),
 Ruler("Charlemagne","Frankish Empire","Carolingian",768,814,742,"Emperor"),
 Ruler("Genghis Khan","Mongol Empire","Borjigin",1206,1227,1162,"Khan"),
 Ruler("Akbar","India","Mughal",1556,1605,1542,"Emperor"),
 Ruler("Elizabeth I","England","Tudor",1558,1603,1533,"Queen"),
 Ruler("Louis XIV","France","Bourbon",1643,1715,1638,"King (Sun King)"),
 Ruler("Catherine the Great","Russia","Romanov",1762,1796,1729,"Empress"),
 Ruler("Queen Victoria","Britain","Hanover",1837,1901,1819,"Queen"),
 Ruler("Meiji","Japan","Imperial House",1867,1912,1852,"Emperor"),
 Ruler("Shaka Zulu","Zulu Kingdom","Zulu",1816,1828,1787,"King"),
 Ruler("Mansa Musa","Mali Empire","Keita",1312,1337,1280,"Mansa"),
 Ruler("Suleiman the Magnificent","Ottoman Empire","Ottoman",1520,1566,1494,"Sultan"),
]

def by_country(country):
    return [r for r in RULERS if country.lower() in r.country.lower()]

def longest_reigns(n=5):
    return sorted(RULERS,key=lambda r:r.reign_years,reverse=True)[:n]

def shortest_reigns(n=3):
    return sorted(RULERS,key=lambda r:r.reign_years)[:n]

def ruled_in(year):
    return [r.name for r in RULERS if r.reign_start<=year<=r.reign_end]

def century_rulers(century):
    # century 16 means 1501-1600; negative for BC centuries simplified
    start=(century-1)*100+1 if century>0 else century*100
    end=start+99
    return [r.name for r in RULERS if not (r.reign_end<start or r.reign_start>end)]

def average_reign():
    return sum(r.reign_years for r in RULERS)/len(RULERS)

def youngest_accession():
    return min(RULERS,key=lambda r:r.age_at_accession)

def main():
    print("="*64); print("WORLD RULERS DATABASE"); print("="*64)
    for r in sorted(RULERS,key=lambda x:x.reign_start):
        print(f"  {r.name:28} {r.country:16} {r.reign_start:>5} to {r.reign_end:>5}  {r.reign_years:>3} yrs")
    print(f"\nAverage reign: {average_reign():.1f} years across {len(RULERS)} rulers")
    print("\nLongest reigns:")
    for r in longest_reigns(): print(f"  {r.name} ({r.country}): {r.reign_years} years")
    print("\nShortest reigns:")
    for r in shortest_reigns(): print(f"  {r.name}: {r.reign_years} years")
    y=youngest_accession()
    print(f"\nYoungest at accession: {y.name}, age {y.age_at_accession}")
    print("Ruling in 1600:",", ".join(ruled_in(1600)))
    print("Rulers of India:",[r.name for r in by_country("India")])
    print("16th-century rulers:",", ".join(century_rulers(16)))

if __name__=="__main__":
    main()

def rulers_by_title():
    """Count rulers by their title."""
    counts={}
    for r in RULERS: counts[r.title]=counts.get(r.title,0)+1
    return counts

def dynasty_list():
    return sorted(set(r.dynasty for r in RULERS))

def rulers_summary():
    print("\n--- Rulers Summary ---")
    print("  Titles:",rulers_by_title())
    print(f"  Distinct dynasties/houses: {len(dynasty_list())}")
    women=[r.name for r in RULERS if r.title in ("Queen","Empress")]
    print(f"  Queens/empresses in dataset: {', '.join(women)}")
    bc=[r.name for r in RULERS if r.reign_start<0]
    print(f"  BC rulers ({len(bc)}): {', '.join(bc)}")
    oldest_accession=max(RULERS,key=lambda r:r.age_at_accession)
    print(f"  Oldest at accession: {oldest_accession.name}, age {oldest_accession.age_at_accession}")

if __name__=="__main__":
    rulers_summary()
