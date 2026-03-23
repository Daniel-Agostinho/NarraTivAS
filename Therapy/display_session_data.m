function display_session_data(Family)
%% Display each session's data for visual inspection
%
% INPUTS:
%
% Family = Structure with the family's data

n_sessions = size(Family, 2);

Colors = {"#7E2F8E", "#A2142F", "#77AC30", "#4DBEEE", "#EDB120", "#D95319"};

for i = 1:n_sessions

    family_size = size(Family(i).contents.Data, 2);

    figure; sgtitle([Family(i).ID(1:end-3), ', ', Family(i).ID(end-1:end)]);

    for j = 1:family_size
    
        formatted_time = convert_time_format(Family(i).contents.Data(j).session_EDA_time);

        ax(j) = subplot(family_size, 1, j); plot(formatted_time, Family(i).contents.Data(j).session_EDA, 'Color', Colors{j}, 'LineWidth', 1.5);
        xlim([formatted_time(1) formatted_time(end)]); title(Family(i).contents.Data(j).ID);

        clear formatted_time
    end
    
    linkaxes(ax, 'x');

%    saveas(gcf, fullfile('Images', 'N001', [Family(i).ID, '.fig']))

    clear ax

end

end

function formatted_time = convert_time_format(time_vector)
%% Convert array of seconds into hh:mm:ss format
%
% INPUTS:
%
% time_vector = Original array of seconds
%
% OUTPUTS:
%
% formatted_time = Time vector in hh:mm:ss format

time = seconds(time_vector);

time.Format = 'hh:mm:ss';

formatted_time = time;

end