import numpy as np

def chance_yes(score):
    # score: one number, positive leans yes, negative leans no
    # return the chance of yes
    return np.where(score>0, 1/(1+np.exp(-score)), (np.exp(score))/(1+np.exp(score)))
