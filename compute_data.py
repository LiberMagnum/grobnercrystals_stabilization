#!/usr/bin/env sage
from sage.all import * # type: ignore
from grobnercrystals import *
import pickle
import os

if __name__ == '__main__':
    n = 7
    batch_num = int(os.getenv("SLURM_ARRAY_TASK_ID"))
    An = AlternatingSignMatrices(n)
    An_chunks = list(it.batched(An,10))
    chunk = An_chunks[batch_num]
    
    for w in chunk:
        w_mat = w.to_matrix().numpy()

        if w.number_negative_ones()==0:
            continue
        
        if w_mat[n-1,n-1]==1:
            continue

        # only want to check stabilizations for now
        if w_mat[0,0] != 1 and not all([w_mat[0,i]==w_mat[i,0] and w_mat[0,i]==0 for i in range(1,n)]):
            continue

        A = ASM(w_mat)
        wstr = str(A.A.tolist()).replace(" ","")
    
        raw_file_name = 'raw-asm-betti-data/'+wstr+'.pickle'
        html_file_name = 'asm-betti-data/'+wstr+'.html'
    
        exceptions = []
    
        try:
            X = asm_ideal(A.A)
            (I,J) = A.levi_datum()
            betti = X.equivariant_betti(I=I,J=J)
            betti_html = X.equivariant_betti_html(betti=betti)

            with open(raw_file_name,'wb') as f:
                pickle.dump(betti,f)
                
            with open(html_file_name,'w') as f:
                f.write(betti_html)
    
        except:
            exceptions.append(w)

    if exceptions != []:  
        with open('exceptions/ASM-'+str(n)+'-'+str(batch_num)+'.pickle','wb') as f:
            pickle.dump(exceptions,f)

    """  n = 9
        Sn = list(Permutations(n))
        batch_num = int(os.getenv("SLURM_ARRAY_TASK_ID"))
        Sn_chunks = list(it.batched(Sn,10))
        chunk = Sn_chunks[batch_num]
        chunk = [list(elt) for elt in chunk if not list(elt)==[i+1 for i in range(n)]]
    
        for w in chunk:
            wstr = ''
            for i in range(n):
                wstr += str(w[i])
    
            raw_file_name = 'raw-msv-betti-data/'+wstr+'.pickle'
            html_file_name = 'msv-betti-data/'+wstr+'.html'
    
            exceptions = []
    
            try:
                X = eff_msv(w)
                (I,J) = Perm(w).levi_datum()
                betti = X.equivariant_betti(I=I,J=J)
                betti_html = X.equivariant_betti_html(betti=betti)
    
                with open(raw_file_name,'wb') as f:
                    pickle.dump(betti,f)
                
                with open(html_file_name,'w') as f:
                    f.write(betti_html)
    
            except:
                exceptions.append(w)
    
        if exceptions != []:  
            with open('exceptions/'+str(n)+'-'+str(batch_num)+'.pickle','wb') as f:
                pickle.dump(exceptions,f) """