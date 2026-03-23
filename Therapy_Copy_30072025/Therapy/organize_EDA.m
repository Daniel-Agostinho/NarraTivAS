function organize_EDA(path, family)
%% Organize EDA metrics from Ledalab result files
%
% INPUTS:
%
% path = path of Ledalab EDA results
% family = string with family code

EDA_files = dir(fullfile(path, family));
EDA_files([EDA_files.isdir]) = [];
EDA_files(contains({EDA_files.name}, "batchmode_protocol")) = [];

session_pat = 'S' + digitsPattern(1);
session_ID = extract({EDA_files(:).name}, session_pat);
session_ID = unique(session_ID);

ID_pat = '_' + (lettersPattern(1) | alphanumericsPattern(2) | alphanumericsPattern(3)) + '_era';
IDs = extract({EDA_files(:).name}, ID_pat);
IDs = unique(IDs); IDs = erase(IDs, '_'); IDs = erase(IDs, 'era');

for i = 1:length(IDs)
    for j = 1:length(session_ID)
        pat = strcat(session_ID(j), '_', IDs(i));
        file_idx = contains({EDA_files(:).name}, pat);
        
        if sum(file_idx ~= 0)
            EDA = load(fullfile(path, family, EDA_files(file_idx).name));
    
            flds = fieldnames(EDA.results.CDA);
            for k = 1:length(flds)
                Family.(IDs{i}).Session(j).(flds{k}) = EDA.results.CDA.(flds{k})(~EDA.results.Event.nid);
            end
    
            Family.(IDs{i}).Session(j).MeanEDA = EDA.results.Global.Mean(~EDA.results.Event.nid);
            Family.(IDs{i}).Session(j).MaxDeflection = EDA.results.Global.MaxDeflection(~EDA.results.Event.nid);

        end
        
        Family.(IDs{i}).Session(j).ID = session_ID(j);

    end
end

Family.ID = family;

if not(isfolder('EDA_Features'))
    mkdir('EDA_Features');
end

save_path = fullfile('EDA_Features', family);
save(save_path, 'Family', '-v7.3')
end