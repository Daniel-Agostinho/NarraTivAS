function organize_EDA(family)

EDA_files = dir(fullfile('EDA_Results', family));
EDA_files([EDA_files.isdir]) = [];
EDA_files(contains({EDA_files.name}, "batchmode_protocol")) = [];

session_pat = 'S' + digitsPattern(1);
session_ID = extract({EDA_files(:).name}, session_pat);
session_ID = unique(session_ID);

ID_pat = '_' + lettersPattern(1) + '_';
IDs = extract({EDA_files(:).name}, ID_pat);
IDs = unique(IDs); IDs = erase(IDs, '_');

for i = 1:length(IDs)
    for j = 1:length(session_ID)
        pat = strcat(session_ID(j), '_', IDs(i));
        file_idx = contains({EDA_files(:).name}, pat);
        
        if sum(file_idx ~= 0)
            EDA = load(fullfile('EDA_Results', family, EDA_files(file_idx).name));
    
            flds = fieldnames(EDA.results.CDA);
            for k = 1:length(flds)
                Family.(IDs{i}).Session(j).(flds{k}) = EDA.results.CDA.(flds{k});
            end
    
            Family.(IDs{i}).Session(j).MeanEDA = EDA.results.Global.Mean;
            Family.(IDs{i}).Session(j).MaxDeflection = EDA.results.Global.MaxDeflection;
        end
        
    end
end

if not(isfolder('EDA_Features'))
    mkdir('EDA_Features');
end

save_path = fullfile('EDA_Features', family);
save(save_path, 'Family', '-v7.3')
end