import { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Checkbox } from '@/components/ui/checkbox';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select';
import { Slider } from '@/components/ui/slider';
import { Check, AlertCircle } from 'lucide-react';
import { DailyProfileForm } from '@/types';
import { toast } from 'sonner';

interface DailyProfileFormCardProps {
  completed: boolean;
  onSubmit: (form: Partial<DailyProfileForm>) => void;
}

const symptoms = [
  'Headache',
  'Dizziness',
  'Fatigue',
  'Muscle cramps',
  'Dark urine',
  'Dry mouth',
  'Confusion',
];

export function DailyProfileFormCard({ completed, onSubmit }: DailyProfileFormCardProps) {
  const [waterIntake, setWaterIntake] = useState(1500);
  const [urineColor, setUrineColor] = useState([3]);
  const [selectedSymptoms, setSelectedSymptoms] = useState<string[]>([]);
  const [activityLevel, setActivityLevel] = useState<string>('light');
  const [outdoorExposure, setOutdoorExposure] = useState([30]);
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleSubmit = async () => {
    setIsSubmitting(true);
    await new Promise(resolve => setTimeout(resolve, 500));
    
    onSubmit({
      waterIntake,
      urineColor: urineColor[0],
      symptoms: selectedSymptoms,
      activityLevel: activityLevel as DailyProfileForm['activityLevel'],
      outdoorExposure: outdoorExposure[0],
      completed: true,
    });

    toast.success('Daily profile submitted successfully!');
    setIsSubmitting(false);
  };

  if (completed) {
    return (
      <Card className="card-elevated border-success/30 bg-success/5">
        <CardContent className="flex items-center gap-4 py-6">
          <div className="flex h-12 w-12 items-center justify-center rounded-full bg-success/20">
            <Check className="h-6 w-6 text-success" />
          </div>
          <div>
            <h3 className="font-semibold text-success">Daily Profile Completed</h3>
            <p className="text-sm text-muted-foreground">
              You've already completed today's profile. Come back tomorrow!
            </p>
          </div>
        </CardContent>
      </Card>
    );
  }

  return (
    <Card className="card-elevated border-warning/30">
      <CardHeader className="pb-3">
        <div className="flex items-center gap-2">
          <AlertCircle className="h-5 w-5 text-warning" />
          <CardTitle className="text-base">Daily Profile Form</CardTitle>
        </div>
        <p className="text-sm text-muted-foreground">
          Please complete your daily health profile
        </p>
      </CardHeader>
      <CardContent className="space-y-6">
        {/* Water Intake */}
        <div className="space-y-2">
          <Label>Water Intake Today (ml)</Label>
          <Input
            type="number"
            value={waterIntake}
            onChange={(e) => setWaterIntake(Number(e.target.value))}
            min={0}
            max={5000}
            step={100}
          />
          <p className="text-xs text-muted-foreground">Recommended: 2000-2500ml per day</p>
        </div>

        {/* Urine Color */}
        <div className="space-y-2">
          <Label>Urine Color (1=clear, 8=dark)</Label>
          <Slider
            value={urineColor}
            onValueChange={setUrineColor}
            min={1}
            max={8}
            step={1}
          />
          <div className="flex justify-between text-xs text-muted-foreground">
            <span>Clear</span>
            <span>Dark</span>
          </div>
        </div>

        {/* Symptoms */}
        <div className="space-y-3">
          <Label>Any Symptoms?</Label>
          <div className="grid grid-cols-2 gap-2">
            {symptoms.map((symptom) => (
              <div key={symptom} className="flex items-center space-x-2">
                <Checkbox
                  id={symptom}
                  checked={selectedSymptoms.includes(symptom)}
                  onCheckedChange={(checked) => {
                    if (checked) {
                      setSelectedSymptoms([...selectedSymptoms, symptom]);
                    } else {
                      setSelectedSymptoms(selectedSymptoms.filter(s => s !== symptom));
                    }
                  }}
                />
                <label htmlFor={symptom} className="text-sm">
                  {symptom}
                </label>
              </div>
            ))}
          </div>
        </div>

        {/* Activity Level */}
        <div className="space-y-2">
          <Label>Activity Level Today</Label>
          <Select value={activityLevel} onValueChange={setActivityLevel}>
            <SelectTrigger>
              <SelectValue />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="sedentary">Sedentary</SelectItem>
              <SelectItem value="light">Light Activity</SelectItem>
              <SelectItem value="moderate">Moderate Activity</SelectItem>
              <SelectItem value="active">Very Active</SelectItem>
            </SelectContent>
          </Select>
        </div>

        {/* Outdoor Exposure */}
        <div className="space-y-2">
          <Label>Outdoor Exposure (minutes)</Label>
          <Slider
            value={outdoorExposure}
            onValueChange={setOutdoorExposure}
            min={0}
            max={480}
            step={15}
          />
          <p className="text-center text-sm font-medium">{outdoorExposure[0]} minutes</p>
        </div>

        <Button
          className="w-full gradient-primary"
          onClick={handleSubmit}
          disabled={isSubmitting}
        >
          {isSubmitting ? 'Submitting...' : 'Submit Daily Profile'}
        </Button>
      </CardContent>
    </Card>
  );
}
