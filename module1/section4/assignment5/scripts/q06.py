# Name: Prachi | Question 6 - Fault codes across the three shifts

morning = {"E12", "E07", "E31", "E12", "E45"}  # duplicates disappear on their own
evening = {"E07", "E31", "E88"}
night = {"E12", "E88", "E90", "E07"}

known_faults = {"E07", "E12", "E31", "E45", "E88"}

raw_log = ["E12", "E12", "E07", "E12", "E31", "E07"]

watchlist = {"E12", "E88"}

print(f"Morning faults: {sorted(morning)}")
print(f"Evening faults: {sorted(evening)}")
print(f"Night faults  : {sorted(night)}")

every_shift = morning & evening & night
any_time = morning | evening | night
morning_only = morning - evening - night
not_shared_mn = morning ^ night

print(f"\nSeen in every shift        : {sorted(every_shift)}")
print(f"Seen at any time today     : {sorted(any_time)}")
print(f"Morning only               : {sorted(morning_only)}")
print(f"Not shared by morning/night: {sorted(not_shared_mn)}")

unknown_codes = any_time - known_faults
print(f"\nCodes the manual does not explain: {sorted(unknown_codes)}")
print(f"Is E07 a known fault?            {('E07' in known_faults)}")
print(f"Are all morning faults known?    {morning.issubset(known_faults)}")
print(f"Did morning and evening overlap? {not morning.isdisjoint(evening)}")

watchlist.add("E90")
# discard() is safer than remove() because it silently does nothing if the item is absent (no KeyError).
watchlist.discard("E99")
print(f"\nWatchlist: {sorted(watchlist)}")

unique_codes = set(raw_log)
print(f"Raw log     : {raw_log}")
print(f"Unique codes: {sorted(unique_codes)}")
print(f"Repeat count: {len(raw_log) - len(unique_codes)} duplicate entries")

# An ordinary set is mutable (unhashable), so only immutable frozenset objects can live inside another set.
patterns = {frozenset(morning), frozenset(evening), frozenset(night)}
print(f"Distinct fault patterns today: {len(patterns)}")
