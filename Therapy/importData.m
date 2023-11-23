function importData(family, session)
%%
% family - family code
% session - session number (folder name)
%%

files = dir(fullfile('Families',family, session));
files([files.isdir]) = [];

for i = 1:size(files,1)
    data = readtable(fullfile('Families',family, session, files(i).name));
    Session(i).EDA = data.EDA;
    Session(i).t = linspace(0, length(data.EDA)/10, length(data.EDA));
    % Alterar quando tivermos esta info em log
    Session(i).f = 10;
    Session(i).ID = files(i).name(1);

    %log = readtable(fullfile(family, session, 'log', "Log.txt"));

end

if not(isfolder(fullfile('Raw', family)))
    cd Raw\
    mkdir(family);
    cd ../
 end
save(fullfile('Raw', family, sprintf('%s_%s', family, session)), 'Session', '-v7.3')
   
end