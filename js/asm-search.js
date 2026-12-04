$(document).ready(function() {
    var permls = [];
    var curix = -1;
    var backls = [];
    var forwardls = [];
    var w = 0;
    var newW = '';
    var stableW = '';

    $(document).keypress(function (k) {
        var key = k.which;
        if (key==13) {
            w = $('#perm').val();
            w = w.replace(' ','');
            permls = permls.slice(0,curix+1);
            loadPerm(w,true);
            curix += 1;
            updateButtons();
        }
    });

    $('#stabilize').on("click",function(){
        w = permls.at(curix);

        /* 
        Python equivalent: 

        w_eval = eval(w)
        cur_n = len(w_eval[0])
        newW = [[1]+[0]*cur_n]

        for i in range(len(w_eval)):
            newW += [0]+w_eval[I]

        newW = str(newW) */

        var w_eval = JSON.parse(w)
        console.log(w_eval)
        var cur_n = w_eval[0].length
        console.log(cur_n)
        newW = [[1].concat(Array(cur_n).fill(0))]
        console.log(newW)
        for (let i=0; i < w_eval.length; i++) {
            newW = newW.concat([[0].concat(w_eval[i])])
            console.log(newW)
        }
        newW = JSON.stringify(newW)
        console.log(newW)

        $('#perm').val(newW);
        permls = permls.slice(0,curix+1);
        loadPerm(newW,true);
        curix = permls.length;
        updateButtons();
       /*  newW = '1';
        for (let i = 0; i<w.length; i++) {
            newW += `${parseInt(w.at(i))+1}`;
        };
        $('#perm').val(newW);
        permls = permls.slice(0,curix+1);
        loadPerm(newW,true);
        curix = permls.length;
        updateButtons(); */
    });

    $('#forward').on("click",function(){
        curix += 1;
        w = permls.at(curix);
        $('#perm').val(w);
        loadPerm(w,false);
        updateButtons();
    });

    $('#back').on("click",function(){
        curix -= 1;
        w = permls.at(curix);
        $('#perm').val(w);
        loadPerm(w,false);
        updateButtons();
    });

    function loadPerm(w,addnew) {
        var file_name = `./asm-betti-data/${w}.html`
        $.get(file_name, function() {
            $('#betti-container').load(file_name, function() {
                $('#stabilize').prop("disabled",false);
                if (permls.at(-1) != w && addnew) {
                    permls = permls.concat([w]);
                };
            });
        }).fail(function() {
            $('#betti-container').html(
                '<p>Data not found</p>'
            );
        });
    };

    function updateButtons() {
        backls = permls.slice(0,curix);
        forwardls = permls.slice(curix+1);

        if (backls.length != 0) {
            $('#back').prop('disabled',false);
        } else {
            $('#back').prop('disabled',true);
        };

        if (forwardls.length != 0) {
            $('#forward').prop('disabled',false);
        } else {
            $('#forward').prop('disabled',true)
        };
    };
});