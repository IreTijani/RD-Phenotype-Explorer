from itertools import islice
from collections import defaultdict

import hpotk
from hpotk.annotations.load.hpoa import SimpleHpoaDiseaseLoader

base_url = 'https://github.com/obophenotype/human-phenotype-ontology/releases/download/v2023-10-09/'
hpo = hpotk.load_minimal_ontology(base_url + 'hp.json')

loader = SimpleHpoaDiseaseLoader(hpo)
diseases = loader.load(base_url+'phenotype.hpoa')


#TODO: Make it so you can search by phenotype name and phenotype ID
disease_phenotypes = {}
for disease in diseases:
    disease_phenotypes[disease] = {annotation.identifier for annotation in disease.annotations}

#Using an inverted index to make lookup more efficient
phenotypes_to_diseases = defaultdict(set)

for disease,phenotypes in disease_phenotypes.items():
    for phenotype in phenotypes:
        phenotypes_to_diseases[phenotype].add(disease)


#Uses Jaccard similarity to determine best matches
def get_similarity(input_phenotypes):
    similar_diseases = defaultdict(int)

    #TODO: additional steps to check for valid inputs

    for phenotype in input_phenotypes:
        if not phenotypes_to_diseases[phenotype]:
            continue

        for disease in phenotypes_to_diseases[phenotype]:
            similar_diseases[disease] += 1

    results = {}

    for disease,intersection in similar_diseases.items():
        union = len(input_phenotypes | disease_phenotypes[disease])
        results[disease] = intersection/union if union else 0
    
    return sorted(results.items(),
                  key = lambda item:item[1],
                  reverse=True)
