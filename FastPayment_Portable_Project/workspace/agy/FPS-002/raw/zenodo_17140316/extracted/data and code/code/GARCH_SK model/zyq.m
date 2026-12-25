%%%∂¡»Î ˝æ›
clc
clear
% Import of data
addpath('D:\multilayer\thesis\QVAR_CDS\data and code\code\GARCH_SK model')
load('data.mat');
data1= readtable('D:\multilayer\thesis\QVAR_CDS\data and code\original_data\return.csv');
data=table2array(data1(:,2:15));
disp(1);
[parameters, stderrors, LLF, ht1, sk1, ku1, resids, summary] = garchsk(data(:,1), 1, 1, [], options);
disp(2);
[parameters, stderrors, LLF, ht2, sk2, ku2, resids, summary] = garchsk(data(:,2), 1, 1, [], options);
disp(3);
[parameters, stderrors, LLF, ht3, sk3, ku3, resids, summary] = garchsk(data(:,3), 1, 1, [], options);
disp(4);
[parameters, stderrors, LLF, ht4, sk4, ku4, resids, summary] = garchsk(data(:,4), 1, 1, [], options);
disp(5);
[parameters, stderrors, LLF, ht5, sk5, ku5, resids, summary] = garchsk(data(:,5), 1, 1, [], options);
disp(6);
[parameters, stderrors, LLF, ht6, sk6, ku6, resids, summary] = garchsk(data(:,6), 1, 1, [], options);
disp(7);
[parameters, stderrors, LLF, ht7, sk7, ku7, resids, summary] = garchsk(data(:,7), 1, 1, [], options);
disp(8);
[parameters, stderrors, LLF, ht8, sk8, ku8, resids, summary] = garchsk(data(:,8), 1, 1, [], options);
disp(9);
[parameters, stderrors, LLF, ht9, sk9, ku9, resids, summary] = garchsk(data(:,9), 1, 1, [], options);
disp(10);
[parameters, stderrors, LLF, ht10, sk10, ku10, resids, summary] = garchsk(data(:,10), 1, 1, [], options);
disp(11);
[parameters, stderrors, LLF, ht11, sk11, ku11, resids, summary] = garchsk(data(:,11), 1, 1, [], options);
disp(12);
[parameters, stderrors, LLF, ht12, sk12, ku12, resids, summary] = garchsk(data(:,12), 1, 1, [], options);
disp(13);
[parameters, stderrors, LLF, ht13, sk13, ku13, resids, summary] = garchsk(data(:,13), 1, 1, [], options);
disp(14);
[parameters, stderrors, LLF, ht14, sk14, ku14, resids, summary] = garchsk(data(:,14), 1, 1, [], options);

rq=data1(:,1);
ht=array2table([ht1,ht2,ht3,ht4,ht5,ht6,ht7,ht8,ht9,ht10,ht11,ht12,ht13,ht14]);
sk=array2table([sk1,sk2,sk3,sk4,sk5,sk6,sk7,sk8,sk9,sk10,sk11,sk12,sk13,sk14]);
ku=array2table([ku1,ku2,ku3,ku4,ku5,ku6,ku7,ku8,ku9,ku10,ku11,ku12,ku13,ku14]);
rq(1,:) = [];
ht100=[rq,ht];
ku100=[rq,ku];
sk100=[rq,sk];
class(rq)
writetable(ht100,'D:\multilayer\thesis\QVAR_CDS\data and code\code\GARCH_SK model\zht2.csv')
writetable(ku100,'D:\multilayer\thesis\QVAR_CDS\data and code\code\GARCH_SK model\zku2.csv')
writetable(sk100,'D:\multilayer\thesis\QVAR_CDS\data and code\code\GARCH_SK model\zsk2.csv')
