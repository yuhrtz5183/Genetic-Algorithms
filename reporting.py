# Reporting and visualization for the genetic algorithm results

import datetime
import data


def write_required_to_file(output_file, best_schedule, fitness_history, 
                           order_by='time', show_all=True):
    # Write schedule and fitness chart to output file
    with open(output_file, 'w', encoding='utf-8') as f:    
        f.write("FINAL SCHEDULE\n")
        f.write(f"Order by: {order_by.upper()}\n")
        f.write(f"Show: {'All Activities' if show_all else 'First 6 Activities'}\n")
        f.write("-" * 70 + "\n")
        f.write(_format_schedule(best_schedule, order_by=order_by, show_all=show_all))
        f.write("\n\n")
        
        if fitness_history:
            generations = [h['generation'] for h in fitness_history]
            best_fitness = [h['best'] for h in fitness_history]
            avg_fitness = [h['average'] for h in fitness_history]
            worst_fitness = [h['worst'] for h in fitness_history]
            improvements = [h.get('improvement', 0) for h in fitness_history]
            
            # Generate chart image
            try:
                import matplotlib
                matplotlib.use('Agg')  # Use non-interactive backend
                import matplotlib.pyplot as plt
                import os
                
                # Create the plot
                plt.figure(figsize=(10, 6))
                plt.plot(generations, best_fitness, label='Best', color='blue', linewidth=2)
                plt.plot(generations, avg_fitness, label='Average', color='green', linewidth=2)
                plt.plot(generations, worst_fitness, label='Worst', color='red', linewidth=2)
                plt.xlabel('Generation', fontsize=12)
                plt.ylabel('Fitness', fontsize=12)
                plt.title('Fitness Over Generations (Best, Average, Worst)', fontsize=14, fontweight='bold')
                plt.legend(loc='best')
                plt.grid(True, alpha=0.3)
                
                # Save to image file
                image_path = os.path.splitext(output_file)[0] + '_fitness_chart.png'
                plt.savefig(image_path, dpi=150, bbox_inches='tight')
                plt.close()
            except Exception:
                # Silently fail if matplotlib is not available
                pass
            
            # Write data table
            f.write("\nFITNESS DATA GENERATIONS\n")
            f.write("-" * 70 + "\n")
            f.write(f"{'Gen':<6} {'Best':<12} {'Average':<12} {'Worst':<12} {'Improvement'}\n")
            f.write("-" * 70 + "\n")
            
            if len(generations) <= 50:
                indices = list(range(len(generations)))
            else:
                indices = list(range(0, min(10, len(generations))))
                step = max(1, (len(generations) - 20) // 10)
                middle_start = 10
                middle_end = len(generations) - 10
                if middle_end > middle_start:
                    indices.extend(range(middle_start, middle_end, step))
                indices.extend(range(max(0, len(generations) - 10), len(generations)))
                indices = sorted(set(indices))
            
            improvements_list = improvements if improvements else [0] * len(generations)
            for idx in indices:
                if idx < len(generations):
                    gen_num = generations[idx]
                    if idx < len(improvements_list) and improvements_list[idx] != 0:
                        imp_str = f"{improvements_list[idx]:.2f}"
                    elif idx > 0 and idx < len(avg_fitness):
                        prev_avg = avg_fitness[idx - 1]
                        improvement = ((avg_fitness[idx] - prev_avg) / abs(prev_avg)) * 100 if prev_avg != 0 else 0
                        imp_str = f"{improvement:.2f}"
                    else:
                        imp_str = "N/A"
                    f.write(f"{gen_num:<6} {best_fitness[idx]:<12.4f} {avg_fitness[idx]:<12.4f} {worst_fitness[idx]:<12.4f} {imp_str}\n")


def _format_schedule(schedule, order_by='time', show_all=True):
    # Format schedule as string for file output
    lines = []
    
    # Prepare schedule items
    schedule_items = list(schedule.items())
    
    # Sort based on order_by
    if order_by == 'time':
        schedule_items.sort(key=lambda x: (data.get_time_index(x[1][1]), x[0]))
    else:  # order_by == 'activity'
        schedule_items.sort(key=lambda x: x[0])
    
    # Limit if needed
    if not show_all:
        schedule_items = schedule_items[:6]
    
    # Simple header
    lines.append(f"{'Activity':<12} {'Room':<18} {'Time':<8} {'Facilitator':<14} {'Enrollment'}")
    lines.append("-" * 70)
    
    # Add each activity
    for activity, (room, time, facilitator) in schedule_items:
        enrollment = data.ACTIVITIES[activity]["enrollment"]
        capacity = data.ROOMS[room]
        utilization = f"{enrollment}/{capacity}"
        lines.append(f"{activity:<12} {room:<18} {time:<8} {facilitator:<14} {utilization}")
    
    return "\n".join(lines)


def print_schedule(schedule, order_by='time', show_all=True):
    # Print the schedule to terminal
    # Prepare schedule items
    schedule_items = list(schedule.items())
    
    # Sort based on order_by
    if order_by == 'time':
        schedule_items.sort(key=lambda x: (data.get_time_index(x[1][1]), x[0]))
    else:  # order_by == 'activity'
        schedule_items.sort(key=lambda x: x[0])
    
    # Limit if needed
    if not show_all:
        schedule_items = schedule_items[:6]
    
    # Simple header
    print(f"{'Activity':<12} {'Room':<18} {'Time':<8} {'Facilitator':<14} {'Enrollment'}")
    print("-" * 70)
    
    # Print each activity
    for activity, (room, time, facilitator) in schedule_items:
        enrollment = data.ACTIVITIES[activity]["enrollment"]
        capacity = data.ROOMS[room]
        utilization = f"{enrollment}/{capacity}"
        print(f"{activity:<12} {room:<18} {time:<8} {facilitator:<14} {utilization}")

